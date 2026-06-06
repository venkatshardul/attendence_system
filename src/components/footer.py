import streamlit as st

def footer_screen():

    st.markdown("""
        <style>
 
            .custom-footer {
                margin-top: 60px;
                padding: 20px;
                text-align: center;

                background: rgba(255,255,255,0.12);
                backdrop-filter: blur(10px);

                border-radius: 20px;

                color: white;

                font-family: 'Outfit', sans-serif;
                font-size: 15px;
                letter-spacing: 3px;

                box-shadow: 0 8px 32px rgba(0,0,0,0.15);

                transition: transform 0.3s ease;
            }

            .custom-footer:hover {
                transform: scale(1.02);
            }

            .footer-highlight {
                color: #FFD166;
                font-weight: 700;
            }

        </style>

        <div class="custom-footer">
            ✨ Crafted by 
            <span class="footer-highlight">
                Venkat
            </span>
        </div>
    """, unsafe_allow_html=True)