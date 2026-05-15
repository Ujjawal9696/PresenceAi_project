import streamlit as st


def footer_home():
    st.markdown("""
        <div style="
            text-align: center;
            margin-top: 3rem;
            padding: 1.5rem 0 1rem;
            border-top: 1px solid #E2E8F0;
        ">
            <span style="
                font-family: 'Plus Jakarta Sans', sans-serif;
                font-size: 0.82rem;
                color: #94A3B8;
            ">
                Made with ❤️ &nbsp;·&nbsp; PresenceAI &nbsp;·&nbsp; Smart Attendance
            </span>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="
            text-align: center;
            margin-top: 3rem;
            padding: 1rem 0;
            border-top: 1px solid #E2E8F0;
        ">
            <span style="
                font-family: 'Plus Jakarta Sans', sans-serif;
                font-size: 0.78rem;
                color: #CBD5E1;
            ">
                PresenceAI &nbsp;·&nbsp; Powered by AI
            </span>
        </div>
    """, unsafe_allow_html=True)
