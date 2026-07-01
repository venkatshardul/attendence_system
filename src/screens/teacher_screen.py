import streamlit as st
from src.components.dialog_create_subject import create_subject_dialog
from src.components.subject_card import subject_card
from src.components.dialog_share_subject import share_subject_dialog
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login,
     get_teacher_subject
)

from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

from src.components.header import (
    teacher_header,
    header_dashboard
)


def teacher_screen():
    style_background_dashboard()
    style_base_layout()

    if st.session_state.get("is_logged_in", False):
        teacher_dashboard()
        return

    if "teacher_login_type" not in st.session_state:
        st.session_state["teacher_login_type"] = "login"

    if st.session_state["teacher_login_type"] == "login":
        teacher_screen_login()
    else:
        register_screen()

def teacher_dashboard():
    teacher_data = st.session_state.teacher_data

    st.subheader(f"Welcome, {teacher_data['name']}")

    c1, c2 = st.columns([1.2, 1])

    with c1:
        header_dashboard()

    with c2:
        st.subheader(f"Welcome, {teacher_data['name']}")

        if st.button(
            "Log Out",
            type="secondary",
            key="loginback",
            use_container_width=True
        ):
            st.session_state["is_logged_in"] = False

            if "teacher_data" in st.session_state:
                del st.session_state["teacher_data"]

            st.rerun()

    st.divider()

    # Initialize tab state
    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = "take_attendance"

    # Create tabs
    tab1, tab2, tab3 = st.columns(3)

    with tab1:
        type1 = (
            "primary"
            if st.session_state.current_teacher_tab == "take_attendance"
            else "secondary"
        )

        if st.button(
            "Take Attendance",
            type=type1,
            width="stretch"
        ):
            st.session_state.current_teacher_tab = "take_attendance"
            st.rerun()

    with tab2:
        type2 = (
            "primary"
            if st.session_state.current_teacher_tab == "manage_subjects"
            else "secondary"
        )

        if st.button(
            "Manage Subjects",
            type=type2,
            width="stretch"
        ):
            st.session_state.current_teacher_tab = "manage_subjects"
            st.rerun()

    with tab3:
        type3 = (
            "primary"
            if st.session_state.current_teacher_tab == "attendance_record"
            else "secondary"
        )

        if st.button(
            "Attendance Record",
            type=type3,
            width="stretch"
        ):
            st.session_state.current_teacher_tab = "attendance_record"
            st.rerun()

    st.divider()

    # Render selected tab
    if st.session_state.current_teacher_tab == "take_attendance":
        teacher_tab_take_attendence()

    elif st.session_state.current_teacher_tab == "manage_subjects":
        teacher_tab_Manage_Subjects()

    elif st.session_state.current_teacher_tab == "attendance_record":
        teacher_tab_Attendence_Record()
    
#list of all subjects




def teacher_tab_take_attendence():
    st.header("take attendence")


def teacher_tab_Attendence_Record():
    st.header("Attendence_Record")


def teacher_tab_Manage_Subjects():

    teacher_id = st.session_state.teacher_data["teacher_id"]

    col1, col2 = st.columns(2)

    with col1:
        st.header("Manage Subjects")

    with col2:
        if st.button("Create New Subject"):
            create_subject_dialog(teacher_id)

    subjects = get_teacher_subject(teacher_id)

    # Debugging
    st.write("Teacher ID:", teacher_id)
    st.write("Subjects:", subjects)

    if subjects:

        st.success(f"Found {len(subjects)} subject(s)")

        for sub in subjects:

            stats = [
                ("👨‍🎓", "Students", sub.get("total_students", 0)),
                ("📚", "Classes", sub.get("total_classes", 0)),
            ]

            def share_btn(sub=sub):
                if st.button(
                    f"Share Code {sub['name']}",
                    key=f"share_{sub['subject_code']}"
                ):
                    share_subject_dialog(
                        sub["name"],
                        sub["subject_code"]
                    )

            subject_card(
                name=sub["name"],
                code=sub["subject_code"],
                stats=stats,
                footer_callback=share_btn
            )

    else:
        st.info("No subjects found")





def teacher_screen_login():

    c1, c2 = st.columns([1.2, 1])

    with c1:
        teacher_header()

    with c2:

        st.markdown("## Teacher Login")

        if st.button(
            "⬅ Go Back To Home",
            type="secondary",
            key="loginback",
            use_container_width=True
        ):
            st.session_state["login_type"] = None
            st.session_state["teacher_login_type"] = "login"
            st.rerun()

        st.markdown("---")

        with st.container(border=True):

            st.markdown("#### Welcome Back")
            st.caption("Login to access your SnapClass dashboard")

            teacher_username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )

            teacher_pass = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            st.write("")

            col1, col2 = st.columns(2)

            with col1:
                login_btn = st.button(
                    "Login",
                    type="primary",
                    use_container_width=True
                )

            with col2:
                register_btn = st.button(
                    "Register",
                    use_container_width=True
                )

            if login_btn:

                if not teacher_username or not teacher_pass:
                    st.error("Please enter username and password.")

                else:

                    teacher = teacher_login(
                        teacher_username,
                        teacher_pass
                    )

                    if teacher:
                        st.session_state["teacher_data"] = teacher
                        st.session_state["is_logged_in"] = True
                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid username or password.")

            if register_btn:
                st.session_state["teacher_login_type"] = "register"
                st.rerun()


def register_teacher(username, name, password, confirm_password):

    if not username or not name or not password or not confirm_password:
        return False, "All fields are required."

    if check_teacher_exists(username):
        return False, "Username already exists."

    if password != confirm_password:
        return False, "Passwords do not match."

    try:
        create_teacher(
            username=username,
            password=password,
            name=name
        )

        return True, "Account created successfully! Please login."

    except Exception as e:
        return False, f"Unexpected Error: {str(e)}"


def register_screen():

    c1, c2 = st.columns([1.2, 1])

    with c1:
        header_dashboard()

    with c2:

        st.markdown("## Teacher Registration")

        if st.button(
            "⬅ Back To Login",
            type="secondary",
            key="back_to_login",
            use_container_width=True
        ):
            st.session_state["teacher_login_type"] = "login"
            st.rerun()

        st.markdown("---")

        with st.container(border=True):

            st.markdown("#### Create Account")
            st.caption("Register your SnapClass teacher profile")

            teacher_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            username = st.text_input(
                "Username",
                placeholder="Choose a username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Confirm your password"
            )

            st.write("")

            register_btn = st.button(
                "Create Account",
                type="primary",
                use_container_width=True
            )

            if register_btn:

                success, message = register_teacher(
                    username=username,
                    name=teacher_name,
                    password=password,
                    confirm_password=confirm_password
                )

                if success:
                    st.success(message)

                    st.session_state["teacher_login_type"] = "login"
                    st.rerun()

                else:
                    st.error(message)