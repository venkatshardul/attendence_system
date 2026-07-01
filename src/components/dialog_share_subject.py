import streamlit as st
import io
import segno


@st.dialog("Create New Subject")
def share_subject_dialog(subject_name, subject_code):

    app_domain = "http://localhost:8501"
    join_url = f"{app_domain}/join?code={subject_code}"

    st.header(f"Join {subject_name}")

    qr = segno.make(join_url)
    out = io.BytesIO()
    qr.save(out, kind="png", scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Copy Link")
        st.code(join_url, language="text")

        st.markdown("### Subject Code")
        st.code(subject_code, language="text")

        st.info(
            "Copy this link or code and share it via WhatsApp, Email, or SMS."
        )

    with col2:
        st.markdown("### Scan to Join")
        st.image(
            out.getvalue(),
            use_container_width=True,
            caption="QR Code for class joining"
        )