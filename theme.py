
import streamlit as st


def apply_theme():
    st.markdown(
        """
        <style>
        :root {
            --rc-bg: #080d19;
            --rc-panel: #101a2d;
            --rc-border: rgba(148, 170, 214, .19);
            --rc-text: #edf4ff;
            --rc-muted: #9aabc9;
            --rc-cyan: #46e0d0;
        }

        .stApp {
            background:
                radial-gradient(ellipse at 85% 0%,
                rgba(49, 113, 165, .16), transparent 35%),
                #080d19 !important;
            color: var(--rc-text) !important;
        }

        [data-testid="stAppViewContainer"] > .main {
            background: transparent !important;
        }

        .block-container {
            max-width: 1600px;
            padding-top: 1.7rem;
            padding-bottom: 2.4rem;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(
                180deg, #101a2e 0%, #0a1020 100%
            ) !important;
            border-right: 1px solid var(--rc-border);
        }

        [data-testid="stSidebar"] [role="radiogroup"] {
            gap: .35rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label {
            border: 1px solid transparent;
            border-radius: 11px;
            padding: .48rem .65rem;
            margin: 0;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:hover {
            background: rgba(88, 119, 180, .15);
            border-color: rgba(123, 155, 225, .22);
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
            background: linear-gradient(
                100deg,
                rgba(76, 101, 226, .26),
                rgba(49, 198, 190, .11)
            );
            border-color: rgba(70, 224, 208, .45);
        }

        h1, h2, h3, h4 {
            color: #f5f8ff !important;
            letter-spacing: -.025em;
        }

        p, li, label {
            color: #c1cde3;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--rc-muted) !important;
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(
                145deg, #182742, #0e182a
            ) !important;
            border: 1px solid var(--rc-border) !important;
            border-radius: 17px !important;
            padding: 1.05rem 1.15rem !important;
            box-shadow: 0 10px 28px rgba(0, 0, 0, .16);
            min-height: 105px;
        }

        div[data-testid="stMetricLabel"] {
            color: #a9bad8 !important;
        }

        div[data-testid="stMetricValue"] {
            color: #f5f8ff !important;
            font-weight: 800 !important;
        }

        div[data-testid="stForm"] {
            background: rgba(15, 26, 46, .9) !important;
            border: 1px solid var(--rc-border) !important;
            border-radius: 17px !important;
            padding: 1.2rem !important;
        }

        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            background: #101b30 !important;
            border-color: #30415f !important;
            border-radius: 10px !important;
        }

        input, textarea {
            color: var(--rc-text) !important;
        }

        .stButton > button,
        .stFormSubmitButton > button,
        [data-testid="stDownloadButton"] > button {
            min-height: 2.65rem;
            border: 1px solid #6684ff !important;
            border-radius: 11px !important;
            background: linear-gradient(
                105deg, #5269ed, #337fb9
            ) !important;
            color: white !important;
            font-weight: 700 !important;
            transition: .15s ease;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            filter: brightness(1.1);
            border-color: var(--rc-cyan) !important;
            transform: translateY(-1px);
        }

        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            border: 1px solid var(--rc-border) !important;
            border-radius: 13px !important;
            overflow: hidden;
        }

        .hero {
            padding: clamp(1.4rem, 3vw, 2.2rem) !important;
            border-radius: 22px !important;
            background:
                radial-gradient(
                    circle at 88% 12%,
                    rgba(70, 224, 208, .18),
                    transparent 28%
                ),
                linear-gradient(
                    118deg, #19284b, #121d36 58%, #102d3b
                ) !important;
            border: 1px solid rgba(109, 140, 207, .35) !important;
            box-shadow: 0 15px 38px rgba(0, 0, 0, .12);
        }

        .hero-title {
            font-size: clamp(1.8rem, 3.2vw, 2.45rem) !important;
            letter-spacing: -.045em;
        }

        .hero-subtitle {
            line-height: 1.7;
        }

        .section-card {
            background: linear-gradient(
                145deg, #14213a, #0d1729
            ) !important;
            border: 1px solid var(--rc-border) !important;
            border-radius: 16px !important;
            box-shadow: 0 8px 22px rgba(0, 0, 0, .1);
        }

        .status-pill {
            background: rgba(38, 199, 173, .12) !important;
            border: 1px solid rgba(70, 224, 208, .24);
            color: #75f1df !important;
        }

        [data-testid="stPlotlyChart"] {
            background: rgba(13, 23, 41, .36);
            border: 1px solid rgba(148, 170, 214, .10);
            border-radius: 15px;
            padding: .35rem;
        }

        [data-testid="stAlert"] {
            border-radius: 12px !important;
            border: 1px solid var(--rc-border) !important;
        }

        hr {
            border-color: var(--rc-border) !important;
        }

        iframe {
            border-radius: 13px;
        }

        @media (max-width: 800px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }

            div[data-testid="stMetric"] {
                padding: .8rem !important;
                min-height: 90px;
            }
        }

        footer {
            visibility: hidden;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
