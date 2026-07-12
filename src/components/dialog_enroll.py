import streamlit as st
from src.database.db import supabase


@st.dialog("Enroll in Subject")
def enroll_dialog():

    st.write(
        "Enter the subject code provided by your teacher to enroll."
    )

    join_code = st.text_input(
        "Subject Code",
        placeholder="e.g. DSA12"
    )

    if st.button(
        "Enroll Now",
        type="primary",
        use_container_width=True
    ):

        if not join_code:
            st.warning("Please enter a subject code.")
            return

        try:
            # Find subject
            res = (
                supabase
                .table("subject")
                .select("subject_id,name,subject_code")
                .eq("subject_code", join_code)
                .execute()
            )

            if not res.data:
                st.error("Invalid subject code.")
                return

            subject = res.data[0]

            student_id = (
                st.session_state.student_data["student_id"]
            )

            # Check if already enrolled
            check = (
                supabase
                .table("subject_students")
                .select("id")
                .eq("student_id", student_id)
                .eq("subject_id", subject["subject_id"])
                .execute()
            )

            if check.data:
                st.warning(
                    f"You are already enrolled in {subject['name']}."
                )
                return

            # Enroll student
            enroll = (
                supabase
                .table("subject_students")
                .insert({
                    "student_id": student_id,
                    "subject_id": subject["subject_id"]
                })
                .execute()
            )

            if enroll.data:
                st.success(
                    f"Successfully enrolled in {subject['name']}!"
                )
                st.rerun()

        except Exception as e:
            st.error(f"Enrollment failed: {e}")