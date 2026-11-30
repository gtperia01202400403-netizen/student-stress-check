import streamlit as st
import streamlit.components.v1 as components


def apply_botanical_theme(enable_particles: bool = True):
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        /* Calm warm alabaster background */
        .stApp {
            background-color: #F6F9F7;
            background-image:
                radial-gradient(circle at 12% 15%, rgba(216, 243, 220, 0.55) 0%, transparent 45%),
                radial-gradient(circle at 88% 82%, rgba(251, 207, 232, 0.30) 0%, transparent 42%);
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        /* Sidebar soft botanical tint */
        section[data-testid="stSidebar"] {
            background-color: #EFF5F1;
            border-right: 1px solid #DCE6DF;
        }

        /* Hero banner with blooming blossom tree */
        .botanical-hero {
            background: linear-gradient(135deg, #FFFFFF 0%, #E9F5EE 100%);
            border: 1px solid #DCE6DF;
            border-radius: 18px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 8px 24px rgba(27, 67, 50, 0.06);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.5rem;
        }

        .botanical-kicker {
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #2D6A4F;
            margin-bottom: 0.25rem;
        }

        /* Crisp white cards with soft sage borders */
        .sage-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 14px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(27, 42, 36, 0.04);
        }

        .sage-callout {
            background-color: #E9F5EE;
            border-left: 4px solid #2D6A4F;
            border-radius: 10px;
            padding: 0.95rem 1.15rem;
            margin-top: 0.65rem;
            color: #1B2A24;
        }

        /* Tactile 1-5 Likert pills */
        div[data-testid="stPills"] button {
            background-color: #F6F9F7 !important;
            border: 1px solid #DCE6DF !important;
            border-radius: 10px !important;
            color: #1B2A24 !important;
            font-weight: 500 !important;
            padding: 0.42rem 0.95rem !important;
            transition: all 0.16s ease;
        }

        div[data-testid="stPills"] button:hover {
            border-color: #52B788 !important;
            background-color: #E9F5EE !important;
        }

        div[data-testid="stPills"] button[aria-pressed="true"] {
            background-color: #2D6A4F !important;
            border-color: #2D6A4F !important;
            color: #FFFFFF !important;
            box-shadow: 0 3px 10px rgba(45, 106, 79, 0.22);
        }

        /* Action buttons */
        div.stButton > button {
            background-color: #FFFFFF;
            border: 1px solid #C5D6CB;
            color: #1B2A24;
            border-radius: 10px;
            font-weight: 500;
            transition: all 0.16s ease;
        }
        div.stButton > button:hover {
            border-color: #2D6A4F;
            background-color: #E9F5EE;
            color: #1B4332;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    if enable_particles:
        components.html(
            """
            <script>
            (function() {
                const parentDoc = window.parent.document;
                let canvas = parentDoc.getElementById('botanical-particle-canvas');
                if (canvas) return;

                canvas = parentDoc.createElement('canvas');
                canvas.id = 'botanical-particle-canvas';
                canvas.style.position = 'fixed';
                canvas.style.top = '0';
                canvas.style.left = '0';
