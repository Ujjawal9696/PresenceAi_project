import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: #0A0A1A !important;
                background-image:
                    radial-gradient(ellipse 80% 60% at 20% 10%, rgba(88, 101, 242, 0.35) 0%, transparent 60%),
                    radial-gradient(ellipse 60% 50% at 85% 85%, rgba(235, 69, 158, 0.25) 0%, transparent 55%),
                    radial-gradient(ellipse 50% 40% at 60% 40%, rgba(88, 101, 242, 0.12) 0%, transparent 50%);
            }

            /* Home screen columns — glassmorphism cards */
            .stApp div[data-testid="stColumn"] {
                background: rgba(255, 255, 255, 0.05) !important;
                backdrop-filter: blur(20px) !important;
                -webkit-backdrop-filter: blur(20px) !important;
                border: 1px solid rgba(255, 255, 255, 0.10) !important;
                padding: 3rem 2.5rem !important;
                border-radius: 2rem !important;
                transition: transform 0.3s ease, box-shadow 0.3s ease !important;
            }

            .stApp div[data-testid="stColumn"]:hover {
                transform: translateY(-6px) !important;
                box-shadow: 0 24px 60px rgba(88, 101, 242, 0.3) !important;
            }

            /* Force text white on dark home bg */
            .stApp div[data-testid="stColumn"] h1,
            .stApp div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stColumn"] h3,
            .stApp div[data-testid="stColumn"] p,
            .stApp div[data-testid="stColumn"] label,
            .stApp div[data-testid="stColumn"] span {
                color: #FFFFFF !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background: #F4F5FF !important;
                background-image:
                    radial-gradient(ellipse 70% 50% at 95% 5%, rgba(88, 101, 242, 0.12) 0%, transparent 55%),
                    radial-gradient(ellipse 50% 40% at 5% 95%, rgba(235, 69, 158, 0.08) 0%, transparent 50%);
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600&display=swap');

        /* ── Hide Streamlit chrome ── */
        #MainMenu, footer, header { visibility: hidden; }

        .block-container {
            padding-top: 2rem !important;
            padding-left: 2.5rem !important;
            padding-right: 2.5rem !important;
            max-width: 1200px !important;
        }

        /* ── Typography ── */
        h1 {
            font-family: 'Syne', sans-serif !important;
            font-weight: 800 !important;
            font-size: 3.2rem !important;
            letter-spacing: -0.03em !important;
            line-height: 1.05 !important;
            background: linear-gradient(135deg, #5865F2 0%, #EB459E 100%);
            -webkit-background-clip: text !important;
            -webkit-text-fill-color: transparent !important;
            background-clip: text !important;
            margin-bottom: 0.2rem !important;
        }

        h2 {
            font-family: 'Syne', sans-serif !important;
            font-weight: 700 !important;
            font-size: 1.8rem !important;
            letter-spacing: -0.02em !important;
            line-height: 1.1 !important;
            color: #1A1A2E !important;
            margin-bottom: 0.15rem !important;
        }

        h3 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 1.2rem !important;
            color: #2D2D4E !important;
        }

        h4, p, label, span, div {
            font-family: 'Outfit', sans-serif !important;
            color: #3A3A5C !important;
        }

        /* ── Divider ── */
        hr {
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, rgba(88,101,242,0.3), transparent) !important;
            margin: 1.5rem 0 !important;
        }

        /* ── PRIMARY button ── */
        button[kind="primary"],
        button[data-testid="baseButton-primary"] {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
            letter-spacing: 0.01em !important;
            background: linear-gradient(135deg, #5865F2, #7B6CF6) !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 14px !important;
            padding: 12px 24px !important;
            box-shadow: 0 4px 20px rgba(88, 101, 242, 0.35) !important;
            transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        }

        button[kind="primary"]:hover,
        button[data-testid="baseButton-primary"]:hover {
            transform: translateY(-3px) scale(1.02) !important;
            box-shadow: 0 8px 30px rgba(88, 101, 242, 0.5) !important;
        }

        /* ── SECONDARY button ── */
        button[kind="secondary"],
        button[data-testid="baseButton-secondary"] {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            background: linear-gradient(135deg, #EB459E, #D63891) !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 14px !important;
            padding: 12px 24px !important;
            box-shadow: 0 4px 20px rgba(235, 69, 158, 0.3) !important;
            transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        }

        button[kind="secondary"]:hover,
        button[data-testid="baseButton-secondary"]:hover {
            transform: translateY(-3px) scale(1.02) !important;
            box-shadow: 0 8px 30px rgba(235, 69, 158, 0.45) !important;
        }

        /* ── TERTIARY button ── */
        button[kind="tertiary"],
        button[data-testid="baseButton-tertiary"] {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 500 !important;
            background: rgba(88, 101, 242, 0.08) !important;
            color: #5865F2 !important;
            border: 1.5px solid rgba(88, 101, 242, 0.25) !important;
            border-radius: 14px !important;
            padding: 12px 24px !important;
            box-shadow: none !important;
            transition: all 0.2s ease !important;
        }

        button[kind="tertiary"]:hover,
        button[data-testid="baseButton-tertiary"]:hover {
            background: rgba(88, 101, 242, 0.15) !important;
            border-color: #5865F2 !important;
            transform: translateY(-2px) !important;
        }

        /* ── Input fields ── */
        input[type="text"],
        input[type="password"],
        .stTextInput input,
        .stSelectbox select {
            font-family: 'Outfit', sans-serif !important;
            background: #FFFFFF !important;
            border: 1.5px solid rgba(88, 101, 242, 0.2) !important;
            border-radius: 12px !important;
            padding: 12px 16px !important;
            font-size: 0.95rem !important;
            color: #1A1A2E !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
        }

        input[type="text"]:focus,
        input[type="password"]:focus,
        .stTextInput input:focus {
            border-color: #5865F2 !important;
            box-shadow: 0 0 0 3px rgba(88, 101, 242, 0.12) !important;
            outline: none !important;
        }

        /* ── Containers / Cards ── */
        div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] > div[data-testid="element-container"] > div[data-testid="stContainer"] {
            background: #FFFFFF !important;
            border: 1px solid rgba(88, 101, 242, 0.12) !important;
            border-radius: 20px !important;
            box-shadow: 0 4px 24px rgba(88, 101, 242, 0.08) !important;
        }

        /* ── Selectbox ── */
        .stSelectbox > div > div {
            background: #FFFFFF !important;
            border: 1.5px solid rgba(88, 101, 242, 0.2) !important;
            border-radius: 12px !important;
        }

        /* ── Spinner ── */
        .stSpinner > div {
            border-top-color: #5865F2 !important;
        }

        /* ── Warning / Info / Error / Success banners ── */
        div[data-testid="stAlert"] {
            border-radius: 14px !important;
            border-left-width: 4px !important;
            font-family: 'Outfit', sans-serif !important;
        }

        /* ── Dataframe ── */
        .stDataFrame {
            border-radius: 16px !important;
            overflow: hidden !important;
            border: 1px solid rgba(88, 101, 242, 0.12) !important;
        }

        /* ── Tab-style buttons row ── */
        div[data-testid="stHorizontalBlock"] button {
            font-size: 0.9rem !important;
        }

        /* ── Subtle page entry animation ── */
        .block-container {
            animation: fadeUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both !important;
        }

        @keyframes fadeUp {
            from { opacity: 0; transform: translateY(18px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        </style>
    """, unsafe_allow_html=True)
