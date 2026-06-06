import streamlit as st


def header_home():
   
    st.markdown("""
        <div style="display:flex; align-items:center; justify-content:center;">
            <img src="src\images\download (2).jpg" width="120">
        </div>

        <h1 style="
            display:flex;
            justify-content:center;
            color:#1acad6;
                letter-spacing:4px
        ">
            SnapClass
        </h1>
    """, unsafe_allow_html=True)