import streamlit as st


def header_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            margin-bottom: 2rem;
            margin-top: 1.5rem;
            gap: 12px;
        ">
            <img src='{logo_url}' style='height: 90px; border-radius: 20px;' />
            <div style="text-align: center;">
                <div style="
                    font-family: 'Bricolage Grotesque', 'Plus Jakarta Sans', sans-serif;
                    font-size: 2.6rem;
                    font-weight: 800;
                    letter-spacing: -0.04em;
                    line-height: 1;
                    color: #0F172A;
                ">PRESENCE<span style="color: #2563EB;">AI</span></div>
                <div style="
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    font-size: 0.9rem;
                    color: #64748B;
                    margin-top: 4px;
                    letter-spacing: 0.05em;
                    text-transform: uppercase;
                ">Smart Attendance System</div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="
            display: flex;
            align-items: center;
            gap: 12px;
        ">
            <img src='{logo_url}' style='height: 52px; border-radius: 12px;' />
            <div>
                <div style="
                    font-family: 'Bricolage Grotesque', 'Plus Jakarta Sans', sans-serif;
                    font-size: 1.4rem;
                    font-weight: 800;
                    letter-spacing: -0.03em;
                    line-height: 1;
                    color: #0F172A;
                ">PRESENCE<span style="color: #2563EB;">AI</span></div>
                <div style="
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    font-size: 0.72rem;
                    color: #94A3B8;
                    letter-spacing: 0.06em;
                    text-transform: uppercase;
                ">Smart Attendance</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
