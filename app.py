import streamlit as st

from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen
from src.screens.home_screen import home_screen
from src.components.auto_enroll_dialog import auto_enroll_dialog


def main():

    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None

    # Show auto-enrollment dialog first
    join_code = st.query_params.get("join_code")

    if (
        st.session_state.get("is_logged_in")
        and st.session_state.get("user_role") == "student"
        and join_code
    ):
        auto_enroll_dialog(join_code)

    # Then render the appropriate screen
    if st.session_state["login_type"] == "teacher":
        teacher_screen()

    elif st.session_state["login_type"] == "student":
        student_screen()

    else:
        home_screen()


if __name__ == "__main__":
    main()