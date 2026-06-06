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


def header_dashboard():

        st.markdown("""
        <div style="display:flex; align-items:center; justify-content:center;">
            <img src="src/components/logo.png" width="120">
        </div>

        <h1 style="
            display:flex;
            justify-content:center;
            align-item:center,
            color:#1acad6;
            letter-spacing:2px
            padding:23px
        ">
            SnapClass
        </h1>
    """, unsafe_allow_html=True)
        

def teacher_header():
    st.markdown("""
    <div style="
        padding: 30px 20px;
        border-radius: 15px;
        background-color: #E0E3FF;
        text-align: center;
    ">
        <h1 style="
            margin: 0;
            color: #5865F2;
            font-size: 40px;
        ">
            👨‍🏫 Teacher Portal
        </h1>

      
    </div>
    """, unsafe_allow_html=True)