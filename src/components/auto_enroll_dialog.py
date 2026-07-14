import time
import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student_to_subject


@st.dialog("Quick Enrollment")
def auto_enroll_dialog(subject_code):

    # Ensure the student is logged in
    if "student_data" not in st.session_state:
        return

    student_id = st.session_state.student_data["student_id"]

    # Find the subject using the join code
    res = (
        supabase
        .table("subject")
        .select("subject_id, name")
        .eq("subject_code", subject_code)
        .execute()
    )

    if not res.data:
        st.error("Subject Code Not Found")

        if st.button("Close"):
            st.query_params.clear()
            st.rerun()

        return

    subject = res.data[0]

    # Check whether the student is already enrolled
    check = (
        supabase
        .table("subject_students")
        .select("*")
        .eq("student_id", student_id)
        .eq("subject_id", subject["subject_id"])
        .execute()
    )

    if check.data:
        st.info(f"You are already enrolled in **{subject['name']}**.")

        if st.button("Got it", use_container_width=True):
            st.query_params.clear()
            st.rerun()

        return

    st.markdown(
        f"### Would you like to enroll in **{subject['name']}**?"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("No Thanks", use_container_width=True):
            st.query_params.clear()
            st.rerun()

    with col2:
        if st.button(
            "Yes, Enroll Now!",
            type="primary",
            use_container_width=True,
        ):
            enroll_student_to_subject(
                student_id,
                subject["subject_id"],
            )

            st.success("Successfully enrolled!")
            st.query_params.clear()

            time.sleep(1)
            st.rerun()