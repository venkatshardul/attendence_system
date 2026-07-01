import streamlit as st

def subject_card(name, code, stats=None, footer_callback=None):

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
        </div>
        """,
        unsafe_allow_html=True
    )

    if stats:
        cols = st.columns(len(stats))

        for col, (icon, label, value) in zip(cols, stats):
            with col:
                st.metric(
                    label=f"{icon} {label}",
                    value=value
                )

    if footer_callback:
        footer_callback()