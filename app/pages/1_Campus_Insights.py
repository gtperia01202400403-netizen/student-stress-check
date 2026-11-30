"""Campus Insights: Cohort Data & Psychometric Research Findings."""
import base64
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.insights import load_insights  # noqa: E402
from src.scoring import load_reference  # noqa: E402

st.set_page_config(
    page_title="Campus Insights // Student Stress Check",
    page_icon="📊",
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
        border: 1px solid #DCE6DF;
        border-radius: 18px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 4px 16px rgba(27, 67, 50, 0.04);
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1.5rem;
    }
    .hero-badge {
        display: inline-block; background-color: #E9F5EE; color: #2D6A4F;
        font-size: 0.75rem; font-weight: 600; padding: 4px 12px; border-radius: 999px; margin-bottom: 0.55rem;
    }
    .kpi-card {
        background-color: #FFFFFF; border: 1px solid #DCE6DF; border-radius: 16px;
        padding: 1.15rem 1.3rem; box-shadow: 0 3px 12px rgba(27, 42, 36, 0.03);
    }
    .sage-card {
        background-color: #FFFFFF; border: 1px solid #DCE6DF; border-radius: 16px;
        padding: 1.35rem 1.5rem; margin-bottom: 1rem; box-shadow: 0 3px 12px rgba(27, 42, 36, 0.03);
    }
    .takeaway-box {
        background-color: #E9F5EE; border-left: 4px solid #2D6A4F; border-radius: 10px;
        padding: 0.85rem 1.05rem; margin-top: 0.65rem; font-size: 0.88rem; color: #1B2A24;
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
insights = load_insights()
TREE_URI = get_oak_tree_data_uri()

AREA_LABELS = {
    "exam_sleep": "Exams & Sleep",
    "study_difficulty": "Academic Workload",
    "financial": "Financial Well-Being",
    "social": "Campus & Social",
}

st.markdown(
    f"""
    <div class="botanical-hero">
        <div style="max-width:650px;">
            <span class="hero-badge">📊 Cohort Research Observatory &nbsp;•&nbsp; N = {ref['n_respondents']} Students</span>
            <h1 style="margin:0 0 0.4rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2rem; color:#1B2A24;">
                Campus Stress Insights
            </h1>
            <p style="margin:0; font-size:0.95rem; color:#52665D; line-height:1.6;">
                Explore how stress distributes across university student clusters and academic dimensions.
                These aggregated findings highlight broad campus patterns rather than individual diagnoses.
            </p>
        </div>
        <div style="flex-shrink:0;">
            <img src="{TREE_URI}" style="width:155px; height:auto; display:block;" alt="Oak Tree"/>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top 4 KPI Summary Cards
n_total = ref["n_respondents"]
higher_pct = int(round((ref["group_sizes"]["Higher"] / n_total) * 100))
mod_pct = int(round((ref["group_sizes"]["Moderate"] / n_total) * 100))
low_pct = 100 - higher_pct - mod_pct

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f'<div class="kpi-card"><div style="font-size:0.75rem; font-weight:700; color:#52665D; text-transform:uppercase;">Sample Size</div>'
        f'<div style="font-size:2rem; font-weight:700; color:#1B2A24; margin:4px 0;">{n_total}</div>'
        f'<div style="font-size:0.82rem; color:#52665D;">Surveyed university students across all stages</div></div>',
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f'<div class="kpi-card"><div style="font-size:0.75rem; font-weight:700; color:#52665D; text-transform:uppercase;">Higher Stress Group</div>'
        f'<div style="font-size:2rem; font-weight:700; color:#C84B31; margin:4px 0;">{higher_pct}%</div>'
        f'<div style="font-size:0.82rem; color:#52665D;">Experiencing multi-domain stress elevation</div></div>',
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        '<div class="kpi-card"><div style="font-size:0.75rem; font-weight:700; color:#52665D; text-transform:uppercase;">Top Campus Stressor</div>'
        '<div style="font-size:1.55rem; font-weight:700; color:#2D6A4F; margin:8px 0;">Exams &amp; Sleep</div>'
        '<div style="font-size:0.82rem; color:#52665D;">Highest mean activation across the cohort</div></div>',
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        '<div class="kpi-card"><div style="font-size:0.75rem; font-weight:700; color:#52665D; text-transform:uppercase;">Cluster Partitions</div>'
        '<div style="font-size:2rem; font-weight:700; color:#D97706; margin:4px 0;">k = 3</div>'
        '<div style="font-size:0.82rem; color:#52665D;">Validated Low, Moderate, and Higher profiles</div></div>',
        unsafe_allow_html=True,
    )

st.markdown("<div style='height:1rem;'></div>", unsafe_allow_html=True)

# Two-column charts grid
col_a, col_b = st.columns(2, gap="large")

with col_a:
    st.markdown('<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">Stress Group Distribution</h4>', unsafe_allow_html=True)
    fig_dist = go.Figure()
    for grp, pct, col in [
        ("Lower Stress", low_pct, "#2D6A4F"),
        ("Moderate Stress", mod_pct, "#D97706"),
        ("Higher Stress", higher_pct, "#C84B31"),
    ]:
        fig_dist.add_bar(
            y=["All Students"],
            x=[pct],
            name=grp,
            orientation="h",
            marker_color=col,
            text=f"{grp.split()[0]} {pct}%",
            textposition="inside",
            textfont=dict(color="#FFFFFF", size=12),
        )
    fig_dist.update_layout(
        barmode="stack",
        height=180,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=10, b=30),
        xaxis=dict(range=[0, 100], title="Percentage of Cohort (%)"),
        legend=dict(orientation="h", y=-0.35),
    )
    st.plotly_chart(fig_dist, use_container_width=True)
    st.markdown(
        f'<div class="takeaway-box"><strong>Key Takeaway:</strong> Roughly <strong>{mod_pct + higher_pct}%</strong> of surveyed students fall into either the Moderate ({mod_pct}%) or Higher ({higher_pct}%) stress clusters.</div></div>',
        unsafe_allow_html=True,
    )

with col_b:
    st.markdown('<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">Cluster Centroids by Dimension</h4>', unsafe_allow_html=True)
    dim_items = list(ref["dimensions"].items())
    dim_names = [AREA_LABELS[d] for d, _ in dim_items]
    fig_cent = go.Figure()
    for grp, col in [("Lower", "#2D6A4F"), ("Moderate", "#D97706"), ("Higher", "#C84B31")]:
        c_vals = ref["centroids"][grp]
        means = []
        for _, q_list in dim_items:
            idxs = [int(q[1:]) - 1 for q in q_list]
            means.append(sum(c_vals[i] for i in idxs) / len(idxs))
        fig_cent.add_bar(x=dim_names, y=means, name=f"{grp} Group", marker_color=col)

    fig_cent.update_layout(
        barmode="group",
        height=240,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        yaxis=dict(range=[1, 5], title="Mean Score (1–5)", gridcolor="#E5ECE8"),
        margin=dict(l=10, r=10, t=10, b=30),
        legend=dict(orientation="h", y=-0.28),
    )
    st.plotly_chart(fig_cent, use_container_width=True)
    st.markdown(
        '<div class="takeaway-box"><strong>Key Takeaway:</strong> Students in the <em>Moderate</em> group experience elevated exam and workload stress while maintaining lower financial and social strain.</div></div>',
        unsafe_allow_html=True,
    )

# Subgroup breakdown if present in insights.json
if isinstance(insights, dict) and "subgroups" in insights:
    st.markdown('<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">Subgroup Comparisons</h4>', unsafe_allow_html=True)
    sub_choice = st.selectbox("Compare stress group shares across student demographics:", list(insights["subgroups"].keys()))
    sub_df = pd.DataFrame(insights["subgroups"][sub_choice])
    if not sub_df.empty:
        st.dataframe(sub_df, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
