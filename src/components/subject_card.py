import streamlit as st

def subject_card(name, code, stats=None, footer_callback=None):

    html = f"""
    <div style="
        border:1px solid #ddd;
        border-radius:10px;
        padding:15px;
        margin-bottom:15px;
        background-color:white;
        box-shadow:0 2px 5px rgba(0,0,0,0.1);
    ">
        <h3 style="margin:0;">{name}</h3>
        <p style="color:gray;">Code: {code}</p>
    """

    if stats:
        html += """
        <div style="
            display:flex;
            gap:10px;
            margin-top:10px;
            flex-wrap:wrap;
        ">
        """

        for icon, label, value in stats:
            html += f"""
            <div style="
                background:#f5f5f5;
                padding:10px;
                border-radius:8px;
                min-width:100px;
                text-align:center;
                flex:1;
            ">
                <div style="font-size:22px;">{icon}</div>
                <div style="font-size:12px;color:gray;">{label}</div>
                <div style="font-size:18px;font-weight:bold;">{value}</div>
            </div>
            """

        html += "</div>"

    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()