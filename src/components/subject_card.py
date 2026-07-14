import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):

    st.markdown(
        f"""
        <div style="
            border:2px solid #4CAF50;
            border-radius:12px;
            padding:15px;
            margin-bottom:15px;
            background:#f8f9fa;
        ">
            <h3>{name}</h3>
            <p><b>Code:</b> {code}</p>
            <p><b>Section:</b> {section}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if stats:
        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("📚 Total Classes", stats["total_classes"])

        with c2:
            st.metric("✅ Attended", stats["attended_classes"])

        with c3:
            st.metric("📈 Attendance", f'{stats["attendance_percent"]}%')

    if footer_callback:
        footer_callback()