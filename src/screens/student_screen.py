import streamlit as st
from PIL import Image
import numpy as np
import time


from src.database.db import (
    get_all_students,
    create_student,
    get_student_subject,
    get_student_attendence,
    unenroll_student_from_subject

    
)
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
from src.pipeline.face_pipeline import (
    predict_attendence,
    get_face_embedding,
    train_classifier
)

from src.pipeline.voice_pipeline import get_voice_embedding

from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

from src.components.header import header_dashboard



# ---------------- DASHBOARD ----------------
def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']

    st.subheader(f"Welcome, {student_data['name']}")

    c1, c2 = st.columns([1.2, 1])

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "Log Out",
            type="secondary",
            key="loginback",
            use_container_width=True
        ):
            st.session_state["is_logged_in"] = False
            st.session_state.pop("student_data", None)
            st.rerun()

    st.divider()

    c1, c2 = st.columns(2)

    with c1:
        st.header("Your Enrolled Subjects")

    with c2:
        if st.button(
            "Enroll in Subject",
            type="primary",
            use_container_width=True
        ):
            enroll_dialog()

    st.divider()

    with st.spinner("Loading enrolled subjects..."):
        subjects = get_student_subject(student_id)
        logs = get_student_attendence(student_id)

    # Attendance statistics
    stats_map = {}

    for log in logs:
        sid = log["subject_id"]

        if sid not in stats_map:
            stats_map[sid] = {
                "total": 0,
                "attended": 0
            }

        stats_map[sid]["total"] += 1

        if log["is_present"]:
            stats_map[sid]["attended"] += 1

    cols = st.columns(2)

    for i, sub_node in enumerate(subjects):
        sub = sub_node["subject"]
        sid = sub["subject_id"]

        stats = stats_map.get(
            sid,
            {"total": 0, "attended": 0}
        )

        with cols[i % 2]:

            if st.button(
                f"Unenroll {sub['subject_code']}",
                key=f"unenroll_{sid}"
            ):
                unenroll_student_from_subject(student_id, sid)
                st.rerun()

            subject_card(
                name=sub["name"],
                code=sub["subject_code"],
                section=sub["section"],
                stats={
                    "total_classes": stats["total"],
                    "attended_classes": stats["attended"],
                    "attendance_percent": (
                        round(
                            stats["attended"] * 100 / stats["total"],
                            1
                        )
                        if stats["total"] > 0 else 0
                    )
                }
            )
# ---------------- MAIN SCREEN ----------------


def student_screen():

    style_background_dashboard()
    style_base_layout()

    # ---------------- SESSION INIT FIX ----------------
    if "student_data" in st.session_state:
        student_dashboard()
        return

    if "show_registration" not in st.session_state:
        st.session_state["show_registration"] = False

    if "captured_img" not in st.session_state:
        st.session_state["captured_img"] = None

    # ---------------- HEADER ----------------
    c1, c2 = st.columns(2, vertical_alignment="center", gap="large")

    with c1:
        header_dashboard()

    with c2:
        if st.button("⬅ Go Back To Home", type="secondary", key="loginback"):
            st.session_state["login_type"] = None
            st.session_state["teacher_login_type"] = "login"
            st.rerun()

    st.header("Login using Face Recognition", text_alignment="center")

    # ---------------- CAMERA INPUT ----------------
    photo_source = st.camera_input("Position your face in center")

    # ---------------- LOGIN FLOW ----------------
    if photo_source:

        img = np.array(Image.open(photo_source))
        st.session_state["captured_img"] = img

        with st.spinner("AI Scanning..."):
            detected, all_ids, num_faces = predict_attendence(img)

        if num_faces == 0:
            st.warning("Face not found")

        elif num_faces > 1:
            st.warning("Multiple faces found")

        else:
            if detected:

                student_id = next(iter(detected.keys()), None)

                all_students = get_all_students()

                student = next(
                    (s for s in all_students if s["student_id"] == student_id),
                    None
                )

                if student:
                    st.session_state.is_logged_in = True
                    st.session_state.user_role = "student"
                    st.session_state.student_data = student

                    st.toast(f"Welcome back, {student['name']}!")
                    time.sleep(1)
                    st.rerun()

                else:
                    st.info("Face not recognised")
                    st.session_state["show_registration"] = True

            else:
                st.info("No match found")
                st.session_state["show_registration"] = True

    # ---------------- REGISTRATION FLOW ----------------
    if st.session_state.get("show_registration"):

        with st.container(border=True):

            st.header("Register New Profile")

            new_name = st.text_input("Enter your name")

            st.subheader("Optional Voice Enrollment")
            audio_data = st.audio_input("Record: I am present")

            if st.button("Create Account", type="primary"):

                if new_name:

                    with st.spinner("Creating profile..."):

                        # ---------------- SAFE IMAGE ----------------
                        img = st.session_state.get("captured_img")

                        if img is None:
                            st.error("No image captured. Please try again.")
                            return

                        encoding = get_face_embedding(img)

                        # ---------------- SAFE ENCODING CHECK ----------------
                        if encoding is not None and len(encoding) > 0:

                            face_emb = np.array(encoding[0]).flatten()
                            face_emb = face_emb / np.linalg.norm(face_emb)

                            voice_emb = None

                            if audio_data is not None:
                                try:
                                    voice_emb = get_voice_embedding(audio_data.read())
                                except Exception as e:
                                    st.warning("Voice embedding failed")
                                    voice_emb = None

                            try:
                                response_data = create_student(
                                    new_name,
                                    face_embedding=face_emb.tolist(),
                                    voice_embedding=voice_emb
                                )

                                st.write("DB Response:", response_data)

                                students = get_all_students()
                                st.write("Total Students:", len(students))

                                st.success("Student Registered Successfully")

                                # reset flow
                                st.session_state["show_registration"] = False

                                train_classifier()

                                st.rerun()

                            except Exception as e:
                                st.error(f"Error: {e}")
                                print("FULL ERROR:", e)

                        else:
                            st.warning("Could not capture facial features. Try better lighting or adjust face.")

                else:
                    st.warning("Please enter your name")