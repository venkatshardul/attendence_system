import streamlit as st
from PIL import Image
import numpy as np
import time
from src.database.db import get_all_students,create_student
from src.pipeline.face_pipeline import predict_attendence,get_face_embedding,train_classifier
from src.pipeline.voice_pipeline import get_voice_embedding
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login
)

from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

from src.components.header import (
    teacher_header,
    header_dashboard
)


import streamlit as st


def student_dashboard():
    st.header("Dashboard")
def student_screen():
    style_background_dashboard()
    style_base_layout()

    if 'student_data' in st.session_state:
        student_dashboard()
        return

    c1, c2 = st.columns(
        2,
        vertical_alignment="center",
        gap="large"
    )

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "⬅ Go Back To Home",
            type="secondary",
            key="loginback",
            use_container_width=True
        ):
            st.session_state["login_type"] = None
            st.session_state["teacher_login_type"] = "login"
            st.rerun()

    st.header("Login using Password", text_alignment="center")

    st.write("")  # instead of st.space()
    st.write("")

  

    photo_Source=st.camera_input("Position your face in center")

    if photo_Source:
        img=np.array(Image.open(photo_Source))

        with st.spinner("AI_Scanning"):
            detected,all_ids,num_faces=predict_attendence(img)

        if num_faces==0:
            st.warning('face not found')

        elif num_faces>1:
            st.warning('Mulltipe Face found')

        else:
            if detected:
                student=list(detected.keys())[0] 
                all_students=get_all_students()
                student = next((s for s in all_students if s['student_id'] == student), None)

                if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'    # fix: typo
                        st.session_state.student_data = student
                        st.toast(f"Welcome back, {student['name']}!")   # fix: typo + spacing
                        time.sleep(1)
                        st.rerun()

                else:
                    st.info('Face not recognised')
                    st.session_state['show_registration'] = True 
    if st.session_state.get('show_registration'):# fix: session state persists across reruns
        with st.container(border=True):
            st.header('Register New Profile')
            new_name = st.text_input('Enter your name', placeholder='e.g. Venkat')   # fix: placeholder as kwarg

            st.subheader('Optional: Voice Enrollment')
            st.info('Enroll for voice-only attendance')


            audio_data = None
            try:
                audio_data = st.audio_input('Record a short phrase like "I am present"')
            except Exception:
                st.error('Audio recording failed!')

            if st.button('Create Account',type='primary'):
                if new_name:
                    with st.spinner('Creating profile'):
                        img=np.array(Image.open(photo_Source))
                        encoding=get_face_embedding(img)
                        if encoding:
                            face_emb=encoding[0].tolist()

                            voice_emb=None
                            if audio_data:
                                voice_emb=get_voice_embedding(audio_data.read())
                            try:
                                response_data = create_student(
                                    new_name,
                                    face_embedding=face_emb,
                                    voice_embedding=voice_emb
    )

                                st.write("Response:", response_data)

                            except Exception as e:
                                st.error(f"Error: {e}")
                                print("FULL ERROR:", e)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'    # fix: typo
                                st.session_state.student_data = response_data[0]
                                st.toast(f"Profile Created, {new_name}!")   # fix: typo + spacing
                                time.sleep(1)
                                st.rerun()

                        else:

                            st.warning('couldnt capture your facial features for ')