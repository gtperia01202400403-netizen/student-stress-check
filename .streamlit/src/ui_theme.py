import streamlit as st

def apply_cognitive_4d_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

    /* Topographic contour + radial ambient glow background matching Figma Shader */
    .stApp {
        background-color: #0B101B;
        background-image:
            radial-gradient(circle at 18% 22%, rgba(56, 189, 248, 0.12) 0%, transparent 42%),
            radial-gradient(circle at 82% 75%, rgba(245, 158, 11, 0.08) 0%, transparent 45%),
            repeating-radial-gradient(circle at 30% 40%, transparent 0, transparent 38px, rgba(56, 189, 248, 0.045) 39px, transparent 40px);
        color: #F1F5F9;
        font-family: 'Inter', sans-serif;
    }

    /* Sidebar dark glass */
    section[data-testid="stSidebar"] {
        background-color: #080C14;
        border-right: 1px solid rgba(56, 189, 248, 0.15);
    }

    /* Monospace lab tags */
    .lab-kicker {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #38BDF8;
        margin-bottom: 0.25rem;
    }

    .live-badge {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        padding: 2px 8px;
        border-radius: 4px;
        background: rgba(56, 189, 248, 0.14);
        border: 1px solid rgba(56, 189, 248, 0.4);
        color: #7DD3FC;
        vertical-align: middle;
        margin-left: 8px;
    }

    /* Dark telemetry cards */
    .cog-card {
        background: rgba(15, 23, 42, 0.82);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 12px;
        padding: 1.15rem 1.25rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }

    .cog-card-amber {
        border-left: 3px solid #F59E0B;
    }

    .cog-card-cyan {
        border-left: 3px solid #38BDF8;
    }

    .metric-val-cyan {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2rem;
        font-weight: 700;
        color: #38BDF8;
        line-height: 1.1;
    }

    .metric-val-amber {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2rem;
        font-weight: 700;
        color: #F59E0B;
        line-height: 1.1;
    }

    /* Style Streamlit pills / radio buttons into numbered 1-5 survey boxes */
    div[data-testid="stPills"] button,
    div[role="radiogroup"] label {
        background-color: #131B2E !important;
        border: 1px solid rgba(148, 163, 184, 0.22) !important;
        border-radius: 8px !important;
        color: #CBD5E1 !important;
        font-family: 'JetBrains Mono', monospace !important;
        transition: all 0.18s ease;
    }

    div[data-testid="stPills"] button[aria-pressed="true"],
    div[role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.25), rgba(245, 158, 11, 0.22)) !important;
        border-color: #F59E0B !important;
        color: #F8FAFC !important;
        box-shadow: 0 0 14px rgba(245, 158, 11, 0.25);
    }

    /* Primary action button ("Synthesize 4D Diagnostic Report") */
    div.stButton > button[kind="primary"],
    div.stButton > button {
        background: linear-gradient(135deg, #1E3A5F 0%, #0F2942 100%);
        border: 1px solid rgba(56, 189, 248, 0.45);
        color: #F8FAFC;
        font-weight: 600;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.18);
    }
    div.stButton > button:hover {
        border-color: #38BDF8;
        box-shadow: 0 0 24px rgba(56, 189, 248, 0.35);
    }
    </style>
    """, unsafe_allow_html=True)
