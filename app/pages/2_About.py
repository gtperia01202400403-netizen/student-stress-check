"""Methodology & Ethics: About Student Stress Check."""
import base64
import sys
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.scoring import load_reference  # noqa: E402

st.set_page_config(
    page_title="Methodology & Ethics // Student Stress Check",
    page_icon="📘",
    layout="wide",
)


def get_oak_tree_data_uri() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" width="260" height="220">
      <ellipse cx="130" cy="198" rx="108" ry="14" fill="#65A30D"/>
      <ellipse cx="130" cy="196" rx="92" ry="10" fill="#84CC16"/>
      <path d="M116 194 C118 162, 118 134, 112 104 L76 76 L84 68 L118 94 L126 56 L136 56 L138 94 L176 66 L184 74 L144 106 C140 134, 142 162, 146 194 Z" fill="#6B4423"/>
      <circle cx="72" cy="108" r="34" fill="#3F7D20"/><circle cx="188" cy="108" r="34" fill="#3F7D20"/>
      <circle cx="96" cy="76" r="38" fill="#3F7D20"/><circle cx="164" cy="76" r="38" fill="#3F7D20"/>
      <circle cx="130" cy="56" r="40" fill="#3F7D20"/><circle cx="130" cy="84" r="38" fill="#55A630"/>
      <circle cx="114" cy="44" r="22" fill="#80B918"/><circle cx="130" cy="72" r="24" fill="#AACC00" opacity="0.75"/>
    </svg>"""
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode('utf-8')).decode('utf-8')}"


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');
    .stApp { background-color: #F6F9F7; color: #1B2A24; font-family: 'Inter', sans-serif; }
    section[data-testid="stSidebar"] { background-color: #EFF5F1; border-right: 1px solid #DCE6DF; }
    [data-testid="stAppViewContainer"], [data-testid="stMain"], .stMainBlockContainer { position: relative; z-index: 2; }
    header[data-testid="stHeader"] { background: transparent; }

    .botanical-hero {
        background: linear-gradient(125deg, #FFFFFF 0%, #F2F8F4 55%, #E6F3EC 100%);
        border: 1px solid #DCE6DF; border-radius: 18px; padding: 1.5rem 2rem; margin-bottom: 1.25rem;
        box-shadow: 0 4px 16px rgba(27, 67, 50, 0.04); display: flex; align-items: center;
        justify-content: space-between; gap: 1.5rem;
    }
    .hero-badge {
        display: inline-block; background-color: #E9F5EE; color: #2D6A4F;
        font-size: 0.75rem; font-weight: 600; padding: 4px 12px; border-radius: 999px; margin-bottom: 0.55rem;
    }
    .sage-card {
        background-color: #FFFFFF; border: 1px solid #DCE6DF; border-radius: 16px;
        padding: 1.45rem 1.65rem; margin-bottom: 1.1rem; box-shadow: 0 3px 12px rgba(27, 42, 36, 0.03);
        line-height: 1.65;
    }
    .sage-callout {
        background-color: #E9F5EE; border-left: 4px solid #2D6A4F; border-radius: 10px;
        padding: 0.95rem 1.15rem; margin-top: 0.75rem; color: #1B2A24;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(
    """
    <script>
    (function() {
        const parentDoc = window.parent.document;
        if (parentDoc.getElementById('botanical-particle-canvas')) return;
        const canvas = parentDoc.createElement('canvas');
        canvas.id = 'botanical-particle-canvas';
        canvas.style.cssText = 'position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:1;';
        parentDoc.body.appendChild(canvas);
        const ctx = canvas.getContext('2d');
        let w = canvas.width = window.parent.innerWidth;
        let h = canvas.height = window.parent.innerHeight;
        const colors = ['#95D5B2', '#74C69D', '#B7E4C7', '#AACC00', '#FBCFE8'];
        const particles = Array.from({ length: 24 }, () => ({
            x: Math.random() * w, y: Math.random() * h, r: 3.5 + Math.random() * 4,
            vx: 0.2 + Math.random() * 0.35, vy: 0.28 + Math.random() * 0.45,
            angle: Math.random() * Math.PI * 2, spin: (Math.random() - 0.5) * 0.02,
            color: colors[Math.floor(Math.random() * colors.length)]
        }));
        function draw() {
            if (!parentDoc.getElementById('botanical-particle-canvas')) return;
            ctx.clearRect(0, 0, w, h);
            for (const p of particles) {
                p.x += p.vx + Math.sin(p.angle) * 0.25; p.y += p.vy; p.angle += p.spin;
                if (p.y > h + 15) { p.y = -15; p.x = Math.random() * w; }
                if (p.x > w + 15) { p.x = -15; }
                ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.angle);
                ctx.globalAlpha = 0.45; ctx.fillStyle = p.color;
                ctx.beginPath(); ctx.ellipse(0, 0, p.r * 1.45, p.r * 0.62, 0.35, 0, Math.PI * 2); ctx.fill();
                ctx.restore();
            }
            requestAnimationFrame(draw);
        }
        draw();
    })();
    </script>
    """,
    height=0,
    width=0,
)

ref = load_reference()
TREE_URI = get_oak_tree_data_uri()

_, center_col, _ = st.columns([0.5, 3.0, 0.5])
with center_col:
    st.markdown(
        f"""
        <div class="botanical-hero">
            <div style="max-width:600px;">
                <span class="hero-badge">📘 Psychometric Documentation &amp; Ethics</span>
                <h1 style="margin:0 0 0.4rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2rem; color:#1B2A24;">
                    Methodology &amp; Research Ethics
                </h1>
                <p style="margin:0; font-size:0.95rem; color:#52665D; line-height:1.6;">
                    How Student Stress Check scores responses, partitions cohort clusters, and protects student privacy.
                </p>
            </div>
            <div style="flex-shrink:0;">
                <img src="{TREE_URI}" style="width:145px; height:auto; display:block;" alt="Oak Tree"/>
            </div>
        </div>

        <div class="sage-card">
            <h3 style="margin-top:0; color:#1B4332;">1. Scoring &amp; Clustering Architecture</h3>
            <p>
                Each of the 15 survey items is rated on a 5-point Likert frequency scale (<strong>1 = Never</strong> to
                <strong>5 = Always</strong>). Your 15-dimensional response vector is compared via Euclidean distance
                against three validated K-Means cluster centroids (<strong>Lower</strong>, <strong>Moderate</strong>, and
                <strong>Higher</strong> stress profiles) derived from <strong>{ref['n_respondents']} university students</strong>.
            </p>
            <div class="sage-callout">
                <strong>Dataset Reference:</strong> Hussen, F. M., Ibrahim, H. M., &amp; Nafea, A. A. (2026).
                <em>Student Psychological Stress Survey Dataset (University of Anbar, Iraq)</em>, Version 2. Mendeley Data.
                <a href="https://doi.org/10.17632/428whwsk6c.2" target="_blank">DOI: 10.17632/428whwsk6c.2</a>
            </div>
        </div>

        <div class="sage-card">
            <h3 style="margin-top:0; color:#1B4332;">2. Privacy &amp; Clinical Boundaries</h3>
            <ul>
                <li><strong>Zero Server Storage:</strong> All scoring and percentile calculations happen transiently in session memory. No responses are logged, stored in a database, or linked to your identity.</li>
                <li><strong>Educational Reflection Only:</strong> Cluster assignments describe statistical similarity to a historical survey cohort and are <em>not</em> a clinical or psychological diagnosis.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sage-card"><h3 style="margin-top:0; color:#1B4332;">3. Psychometric Variable Dictionary</h3>', unsafe_allow_html=True)
    dict_df = pd.DataFrame(
        [
            {"Dimension": "Exams & Sleep", "Items": "Q1, Q2, Q15", "Scale": "1–5 Mean", "Construct Measured": "Exam anxiety and academic sleep-onset disturbance"},
            {"Dimension": "Academic Workload", "Items": "Q3, Q4, Q7, Q8", "Scale": "1–5 Mean", "Construct Measured": "Lecture focus, curriculum difficulty, and project overload"},
            {"Dimension": "Financial Well-Being", "Items": "Q9, Q10", "Scale": "1–5 Mean", "Construct Measured": "Psychological and academic impact of tuition/living costs"},
            {"Dimension": "Campus & Social", "Items": "Q11, Q12, Q13", "Scale": "1–5 Mean", "Construct Measured": "Peer isolation, friendship building, and faculty stress"},
            {"Dimension": "Mood Regulation", "Items": "Q5, Q6, Q14", "Scale": "1–5 Mean", "Construct Measured": "Irritability, exam-period mood shifts, and motivation"},
        ]
    )
    st.dataframe(dict_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)
