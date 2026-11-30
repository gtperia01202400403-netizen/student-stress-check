"""Student Stress Check: Rooted Clarity — Guided 3-Stage Psychometric Check-In.
Run from project root: streamlit run app/app.py
"""
import base64
import json
import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.scoring import load_reference, score_answers  # noqa: E402

st.set_page_config(
    page_title="Student Stress Check",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)


def get_oak_tree_data_uri() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" width="260" height="220">
      <ellipse cx="130" cy="198" rx="108" ry="14" fill="#65A30D"/>
      <ellipse cx="130" cy="196" rx="92" ry="10" fill="#84CC16"/>
      <ellipse cx="122" cy="195" rx="58" ry="6" fill="#3F6212" opacity="0.35"/>
      <path d="M116 194 C118 162, 118 134, 112 104 L76 76 L84 68 L118 94 L126 56 L136 56 L138 94 L176 66 L184 74 L144 106 C140 134, 142 162, 146 194 Z" fill="#6B4423"/>
      <path d="M116 192 C98 193, 82 196, 68 199 C86 198, 102 197, 118 196 Z" fill="#5C3A1D"/>
      <path d="M144 192 C164 193, 180 196, 194 199 C176 198, 158 197, 142 196 Z" fill="#5C3A1D"/>
      <path d="M126 194 L118 201 L126 197 L134 202 L138 195 Z" fill="#4A2E16"/>
      <path d="M124 115 C125 142, 124 168, 122 190 M133 110 C132 140, 134 166, 136 190" stroke="#4A2E16" stroke-width="2.5" stroke-linecap="round" fill="none"/>
      <path d="M115 98 L92 84 M142 98 L168 82" stroke="#4A2E16" stroke-width="3" stroke-linecap="round" fill="none"/>
      <circle cx="72" cy="108" r="34" fill="#3F7D20"/>
      <circle cx="188" cy="108" r="34" fill="#3F7D20"/>
      <circle cx="96" cy="76" r="38" fill="#3F7D20"/>
      <circle cx="164" cy="76" r="38" fill="#3F7D20"/>
      <circle cx="130" cy="56" r="40" fill="#3F7D20"/>
      <circle cx="62" cy="98" r="28" fill="#55A630"/>
      <circle cx="198" cy="98" r="28" fill="#55A630"/>
      <circle cx="88" cy="96" r="32" fill="#55A630"/>
      <circle cx="172" cy="96" r="32" fill="#55A630"/>
      <circle cx="130" cy="84" r="38" fill="#55A630"/>
      <circle cx="106" cy="54" r="30" fill="#55A630"/>
      <circle cx="154" cy="54" r="30" fill="#55A630"/>
      <circle cx="76" cy="82" r="22" fill="#80B918"/>
      <circle cx="182" cy="84" r="22" fill="#80B918"/>
      <circle cx="114" cy="44" r="22" fill="#80B918"/>
      <circle cx="148" cy="48" r="20" fill="#80B918"/>
      <circle cx="130" cy="72" r="24" fill="#AACC00" opacity="0.75"/>
      <circle cx="94" cy="66" r="18" fill="#AACC00" opacity="0.7"/>
      <circle cx="166" cy="68" r="18" fill="#AACC00" opacity="0.7"/>
      <circle cx="60" cy="92" r="15" fill="#AACC00" opacity="0.65"/>
      <circle cx="196" cy="90" r="15" fill="#AACC00" opacity="0.65"/>
    </svg>"""
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode('utf-8')).decode('utf-8')}"


def inject_botanical_ui(enable_particles: bool = True) -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        .stApp {
            background-color: #F6F9F7;
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        section[data-testid="stSidebar"] {
            background-color: #EFF5F1;
            border-right: 1px solid #DCE6DF;
        }

        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        .stMainBlockContainer {
            position: relative;
            z-index: 2;
        }

        header[data-testid="stHeader"] {
            background: transparent;
        }

        .top-navbar {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 0.85rem 1.35rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 2px 10px rgba(27, 42, 36, 0.03);
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 1rem;
        }

        .brand-wrap {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .brand-icon-circle {
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background-color: #E9F5EE;
            border: 1px solid #DCE6DF;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
        }

        .academic-pill {
            background-color: #E9F5EE;
            color: #2D6A4F;
            font-size: 0.72rem;
            font-weight: 600;
            padding: 2px 9px;
            border-radius: 999px;
            margin-left: 6px;
        }

        .landing-hero {
            background: linear-gradient(135deg, #FFFFFF 0%, #F1F8F4 55%, #E4F2EA 100%);
            border: 1px solid #DCE6DF;
            border-radius: 22px;
            padding: 2.5rem 2.75rem;
            margin: 0.75rem 0 1.25rem 0;
            box-shadow: 0 10px 28px rgba(27, 67, 50, 0.05);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 2rem;
        }

        .hero-badge {
            display: inline-block;
            background-color: #E9F5EE;
            color: #2D6A4F;
            font-size: 0.76rem;
            font-weight: 600;
            padding: 5px 13px;
            border-radius: 999px;
            margin-bottom: 0.85rem;
        }

        .sage-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 1.45rem 1.65rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(27, 42, 36, 0.03);
        }

        .sage-callout {
            background-color: #E9F5EE;
            border-left: 4px solid #2D6A4F;
            border-radius: 10px;
            padding: 0.95rem 1.15rem;
            margin-top: 0.75rem;
            color: #1B2A24;
        }

        div[data-testid="stPills"] button {
            background-color: #F6F9F7 !important;
            border: 1px solid #DCE6DF !important;
            border-radius: 10px !important;
            color: #1B2A24 !important;
            font-weight: 500 !important;
            padding: 0.48rem 1.05rem !important;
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

        div.stButton > button[kind="primary"] {
            background-color: #2D6A4F !important;
            border: 1px solid #2D6A4F !important;
            color: #FFFFFF !important;
            border-radius: 999px !important;
            font-weight: 600 !important;
            padding: 0.65rem 1.5rem !important;
            box-shadow: 0 4px 14px rgba(45, 106, 79, 0.22);
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #1B4332 !important;
            border-color: #1B4332 !important;
        }

        div.stButton > button[kind="secondary"] {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            color: #1B2A24;
            border-radius: 10px;
            font-weight: 500;
        }
        div.stButton > button[kind="secondary"]:hover {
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
                canvas.style.width = '100vw';
                canvas.style.height = '100vh';
                canvas.style.pointerEvents = 'none';
                canvas.style.zIndex = '1';
                parentDoc.body.appendChild(canvas);

                const ctx = canvas.getContext('2d');
                let w = canvas.width = window.parent.innerWidth;
                let h = canvas.height = window.parent.innerHeight;

                window.parent.addEventListener('resize', () => {
                    w = canvas.width = window.parent.innerWidth;
                    h = canvas.height = window.parent.innerHeight;
                });

                const colors = ['#95D5B2', '#74C69D', '#B7E4C7', '#AACC00', '#FBCFE8'];
                const particles = Array.from({ length: 24 }, () => ({
                    x: Math.random() * w,
                    y: Math.random() * h,
                    r: 3.5 + Math.random() * 4,
                    vx: 0.2 + Math.random() * 0.35,
                    vy: 0.28 + Math.random() * 0.45,
                    angle: Math.random() * Math.PI * 2,
                    spin: (Math.random() - 0.5) * 0.02,
                    color: colors[Math.floor(Math.random() * colors.length)]
                }));

                function draw() {
                    if (!parentDoc.getElementById('botanical-particle-canvas')) return;
                    ctx.clearRect(0, 0, w, h);
                    for (const p of particles) {
                        p.x += p.vx + Math.sin(p.angle) * 0.25;
                        p.y += p.vy;
                        p.angle += p.spin;
                        if (p.y > h + 15) { p.y = -15; p.x = Math.random() * w; }
                        if (p.x > w + 15) { p.x = -15; }
                        ctx.save();
                        ctx.translate(p.x, p.y);
                        ctx.rotate(p.angle);
                        ctx.globalAlpha = 0.45;
                        ctx.fillStyle = p.color;
                        ctx.beginPath();
                        ctx.ellipse(0, 0, p.r * 1.45, p.r * 0.62, 0.35, 0, Math.PI * 2);
                        ctx.fill();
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
    else:
        components.html(
            """
            <script>
            const existing = window.parent.document.getElementById('botanical-particle-canvas');
            if (existing) existing.remove();
            </script>
            """,
            height=0,
            width=0,
        )


CHOICES = ["Never", "Rarely", "Sometimes", "Often", "Always"]

QUESTIONS = [
    "I feel nervous before or during exams.",
    "I find it difficult to fall asleep because of thinking about studying or examinations.",
    "I have trouble concentrating during lectures.",
    "My mind becomes distracted quickly when I start studying.",
    "I feel irritable or easily angered due to academic pressure.",
    "My mood changes noticeably during examination periods.",
    "I find the curriculum more difficult than I can comprehend.",
    "I feel helpless when coursework accumulates or when there are many university projects.",
    "Tuition fees or living costs represent a psychological burden for me.",
    "Financial pressures affect my concentration and academic performance.",
    "I feel isolated or lonely within the university environment.",
    "I find it difficult to build friendships or maintain positive relationships with classmates.",
    "I feel that my relationship with some professors causes me psychological stress.",
    "I feel sadness or a loss of motivation to continue studying.",
    "I experience insomnia or difficulty sleeping due to persistent thoughts about university matters.",
]

AREA_META = {
    "exam_sleep": ("Step 1 of 4 • Exams & Circadian Rest", "Exams & Sleep", "How upcoming assessments and evening study thoughts affect your rest."),
    "study_difficulty": ("Step 2 of 4 • Academic Workload & Focus", "Academic Workload & Focus", "How lectures, coursework volume, and study concentration feel right now."),
    "financial": ("Step 3 of 4 • Financial Well-Being", "Financial Well-Being", "How tuition, living expenses, and financial strain affect your academic focus."),
    "social": ("Step 4 of 4 • Campus Connection & Mood", "Campus & Emotional Balance", "How peer relationships, faculty interactions, and overall mood feel on campus."),
}

GROUP_BADGE_STYLES = {
    "Lower": ("#E9F5EE", "#2D6A4F", "Low Stress Profile"),
    "Moderate": ("#FEF3C7", "#D97706", "Moderate Stress Profile"),
    "Higher": ("#FEE2E2", "#C84B31", "High Stress Profile"),
}

GROUP_TEXT = {
    "Lower": "Your responses align with students reporting **low, balanced stress** across all four university dimensions.",
    "Moderate": "Your responses align with students whose stress concentrates around **exams, sleep, and coursework**, while financial and social strain remain lower.",
    "Higher": "Your responses align with students experiencing **elevated stress across studying, finances, and campus life**, beyond exam periods alone.",
}


@st.cache_data
def get_reference() -> dict:
    return load_reference()


ref = get_reference()
ITEM_KEYS = [f"q{i}" for i in range(1, 16)]
TREE_URI = get_oak_tree_data_uri()

# Session state for the 3-stage flow: "welcome" -> "wizard" -> "results"
if "flow_stage" not in st.session_state:
    st.session_state.flow_stage = "welcome"
if "wizard_step" not in st.session_state:
    st.session_state.wizard_step = 0


def start_checkin() -> None:
    st.session_state.flow_stage = "wizard"
    st.session_state.wizard_step = 0


def load_sample_and_view_results(group: str) -> None:
    for i, value in enumerate(ref["centroids"][group], start=1):
        st.session_state[f"q{i}"] = CHOICES[int(round(value)) - 1]
    st.session_state.flow_stage = "results"


def reset_all() -> None:
    for key in ITEM_KEYS:
        st.session_state[key] = None
    st.session_state.flow_stage = "welcome"
    st.session_state.wizard_step = 0


def level_words(percentile: int) -> str:
    if percentile >= 67:
        return "higher than most students"
    if percentile <= 33:
        return "lower than most students"
    return "around the student average"


def area_chart(result: dict) -> go.Figure:
    names = [AREA_META[d][1] for d in result["dimensions"]]
    you = [v["score"] for v in result["dimensions"].values()]
    avg = [v["cohort_mean"] for v in result["dimensions"].values()]

    fig = go.Figure()
    fig.add_bar(
        y=names,
        x=you,
        orientation="h",
        name="Your Score",
        marker_color="#2D6A4F",
        text=[f"{s:.1f}" for s in you],
        textposition="inside",
        textfont=dict(color="#FFFFFF", size=12),
    )
    fig.add_trace(
        go.Scatter(
            y=names,
            x=avg,
            mode="markers",
            name="Cohort Mean",
            marker=dict(symbol="line-ns", size=28, line=dict(width=4, color="#D97706")),
        )
    )
    fig.update_xaxes(
        range=[1, 5],
        tickvals=[1, 2, 3, 4, 5],
        ticktext=CHOICES,
        gridcolor="#E5ECE8",
        tickfont=dict(color="#52665D", size=11),
    )
    fig.update_yaxes(autorange="reversed", tickfont=dict(color="#1B2A24", size=12))
    fig.update_layout(
        height=290,
        bargap=0.36,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=10, b=35),
        legend=dict(orientation="h", y=-0.22, font=dict(color="#1B2A24")),
    )
    return fig


# --- Top Brand Bar ---
st.markdown(
    f"""
    <div class="top-navbar">
        <div class="brand-wrap">
            <div class="brand-icon-circle">
                <img src="{TREE_URI}" style="width:32px; height:32px; object-fit:contain;" alt="Oak emblem"/>
            </div>
            <div>
                <div style="font-family:'Plus Jakarta Sans',sans-serif; font-weight:700; font-size:1.05rem; color:#1B2A24;">
                    Student Stress Check <span class="academic-pill">Rooted Clarity</span>
                </div>
                <div style="font-size:0.78rem; color:#52665D;">
                    University Psychometric &amp; Cohort Observatory
                </div>
            </div>
        </div>
        <div style="font-size:0.82rem; color:#52665D;">
            Explore <strong>Campus Insights</strong> &amp; <strong>Methodology</strong> in the left sidebar
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

nav_c1, nav_c2, nav_c3 = st.columns([1.2, 4.6, 1.2])
with nav_c1:
    particles_on = st.toggle("🌿 Particles", value=True)
with nav_c3:
    if st.session_state.flow_stage != "welcome":
        st.button("↺ Start Over", on_click=reset_all, use_container_width=True)

inject_botanical_ui(enable_particles=particles_on)

# Build the 4 dimension steps (grouping remaining mood items into Step 4)
dim_keys = list(ref["dimensions"].keys())
step_groups = []
assigned = set()
for idx, d in enumerate(dim_keys):
    nums = [int(q[1:]) for q in ref["dimensions"][d]]
    assigned.update(nums)
    step_groups.append((d, nums))
leftover = [n for n in range(1, 16) if n not in assigned]
if leftover:
    step_groups[-1][1].extend(leftover)


# ==============================================================================
# STAGE 1: CALM WELCOME & HOOK (ZERO CLUTTER)
# ==============================================================================
if st.session_state.flow_stage == "welcome":
    st.markdown(
        f"""
        <div class="landing-hero">
            <div style="max-width: 620px;">
                <span class="hero-badge">🌿 2-Minute Guided Check-In &nbsp;•&nbsp; No Login Required</span>
                <h1 style="margin:0 0 0.75rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2.35rem; line-height:1.2; color:#1B2A24;">
                    Understand what’s weighing on your semester—and where you stand among your peers.
                </h1>
                <p style="margin:0 0 1.1rem 0; font-size:1.02rem; color:#52665D; line-height:1.65;">
                    A quiet, structured reflection calibrated against <strong>{ref['n_respondents']} university student profiles</strong>.
                    Answer 15 short statements across four academic wellness domains to uncover your stress pattern.
                </p>
                <div style="font-size:0.82rem; color:#2D6A4F; font-weight:500;">
                    ✓ Private by design &nbsp;&nbsp;•&nbsp;&nbsp; ✓ Computed locally in memory &nbsp;&nbsp;•&nbsp;&nbsp; ✓ Academic research tool
                </div>
            </div>
            <div style="flex-shrink:0;">
                <img src="{TREE_URI}" style="width:230px; height:auto; display:block;" alt="Oak Tree Illustration"/>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cta_col1, cta_col2, _ = st.columns([1.4, 2.2, 1.4])
    with cta_col1:
        st.button("Begin Your 2-Minute Check-In →", type="primary", on_click=start_checkin, use_container_width=True)

    st.markdown("<div style='height:1.25rem;'></div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size:0.86rem; color:#52665D; margin-bottom:0.5rem;'>"
        "<strong>Curious how the results look first?</strong> Preview a typical student cluster profile:"
        "</div>",
        unsafe_allow_html=True,
    )
    p1, p2, p3, _ = st.columns([1.2, 1.2, 1.2, 1.4])
    p1.button("🌿 Low Stress Profile", on_click=load_sample_and_view_results, args=("Lower",), use_container_width=True)
    p2.button("🍂 Moderate Profile", on_click=load_sample_and_view_results, args=("Moderate",), use_container_width=True)
    p3.button("🌺 High Stress Profile", on_click=load_sample_and_view_results, args=("Higher",), use_container_width=True)


# ==============================================================================
# STAGE 2: GUIDED 4-STEP REFLECTION (ONE DIMENSION AT A TIME)
# ==============================================================================
elif st.session_state.flow_stage == "wizard":
    cur_idx = st.session_state.wizard_step
    dim_key, q_numbers = step_groups[cur_idx]
    kicker, step_title, step_desc = AREA_META[dim_key]

    answers = [st.session_state.get(k) for k in ITEM_KEYS]
    answered_total = sum(a is not None for a in answers)

    _, center_col, _ = st.columns([0.6, 2.8, 0.6])
    with center_col:
        st.progress(answered_total / 15, text=f"Overall Progress: {answered_total} of 15 statements answered")
        st.markdown(
            f"""
            <div class="sage-card" style="margin-top:0.5rem;">
                <div style="font-size:0.75rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#2D6A4F;">
                    {kicker}
                </div>
                <h2 style="margin:0.2rem 0 0.3rem 0; font-family:'Plus Jakarta Sans',sans-serif; color:#1B2A24;">
                    {step_title}
                </h2>
                <p style="margin:0; font-size:0.9rem; color:#52665D;">{step_desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sage-card">', unsafe_allow_html=True)
        for n in q_numbers:
            st.markdown(f"**{n}.** {QUESTIONS[n - 1]}")
            st.pills(
                label=f"Statement {n}",
                options=CHOICES,
                selection_mode="single",
                key=f"q{n}",
                label_visibility="collapsed",
            )
            st.markdown("<div style='height:0.4rem;'></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        step_complete = all(st.session_state.get(f"q{n}") is not None for n in q_numbers)
        if not step_complete:
            st.caption("Select an option for each statement above to continue.")

        b_back, _, b_next = st.columns([1, 1.5, 1.3])
        with b_back:
            if cur_idx == 0:
                if st.button("← Back to Intro", use_container_width=True):
                    st.session_state.flow_stage = "welcome"
                    st.rerun()
            else:
                if st.button("← Previous Section", use_container_width=True):
                    st.session_state.wizard_step -= 1
                    st.rerun()

        with b_next:
            if cur_idx < len(step_groups) - 1:
                if st.button("Continue →", type="primary", disabled=not step_complete, use_container_width=True):
                    st.session_state.wizard_step += 1
                    st.rerun()
            else:
                all_done = all(st.session_state.get(k) is not None for k in ITEM_KEYS)
                if st.button("See My Stress Profile →", type="primary", disabled=not all_done, use_container_width=True):
                    st.session_state.flow_stage = "results"
                    st.rerun()


# ==============================================================================
# STAGE 3: PERSONAL PROFILE & COHORT COMPARISON
# ==============================================================================
elif st.session_state.flow_stage == "results":
    answers = [st.session_state.get(k) for k in ITEM_KEYS]
    if any(a is None for a in answers):
        st.session_state.flow_stage = "wizard"
        st.rerun()

    numeric_answers = [CHOICES.index(a) + 1 for a in answers]
    result = score_answers(numeric_answers, ref)
    composite_score = int(round(((sum(numeric_answers) / 15 - 1) / 4) * 100))
    ranked = sorted(result["dimensions"].items(), key=lambda kv: kv[1]["percentile"], reverse=True)
    top_dim, top_vals = ranked[0]
    pill_bg, pill_fg, pill_label = GROUP_BADGE_STYLES[result["group"]]

    res_left, res_right = st.columns([1.15, 1.35], gap="large")

    with res_left:
        st.markdown(
            f"""
            <div class="sage-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-size:0.75rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#2D6A4F;">
                        YOUR ROOTED CLARITY PROFILE
                    </span>
                    <span style="background:{pill_bg}; color:{pill_fg}; font-size:0.78rem; font-weight:700; padding:4px 12px; border-radius:999px;">
                        {pill_label}
                    </span>
                </div>
                <div style="display:flex; align-items:baseline; gap:12px; margin:1rem 0 0.35rem 0;">
                    <span style="font-size:3rem; font-weight:700; color:#1B2A24; line-height:1;">{composite_score}</span>
                    <span style="font-size:1rem; color:#52665D;">/ 100 Composite Index</span>
                </div>
                <div style="font-size:0.84rem; color:#52665D; padding-bottom:0.9rem; border-bottom:1px solid #DCE6DF;">
                    Item mean: <strong>{sum(numeric_answers)/15:.2f} / 5.00</strong> &nbsp;•&nbsp;
                    Peak domain: <strong>{AREA_META[top_dim][1]} ({top_vals['percentile']}th percentile)</strong>
                </div>
                <p style="color:#1B2A24; font-size:0.95rem; line-height:1.6; margin-top:0.9rem;">
                    {GROUP_TEXT[result['group']]}
                </p>
                <p style="color:#52665D; font-size:0.84rem; margin-bottom:0;">
                    Matched alongside <strong>{ref['group_sizes'][result['group']]}</strong> of
                    <strong>{ref['n_respondents']}</strong> surveyed university students.
                </p>
            </div>

            <div class="sage-card">
                <div style="font-size:0.75rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#2D6A4F;">
                    Restorative Next Steps
                </div>
                <div class="sage-callout" style="font-size:0.88rem; line-height:1.6;">
                    • Connect with your campus guidance counselor or student wellness center.<br>
                    • Share how you are feeling with a trusted friend, family member, or mentor.<br>
                    • If you ever feel unsafe or overwhelmed, contact your local crisis support line right away.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        act1, act2 = st.columns(2)
        with act1:
            if st.button("✎ Edit My Answers", use_container_width=True):
                st.session_state.flow_stage = "wizard"
                st.session_state.wizard_step = 0
                st.rerun()
        with act2:
            st.download_button(
                label="📥 Export Summary (.JSON)",
                data=json.dumps(result, indent=2),
                file_name="student_stress_summary.json",
                mime="application/json",
                use_container_width=True,
            )

    with res_right:
        st.markdown(
            '<div class="sage-card"><div style="font-size:0.75rem; font-weight:700; letter-spacing:0.08em; '
            'text-transform:uppercase; color:#2D6A4F; margin-bottom:0.4rem;">Dimension Breakdown vs. Campus Cohort</div>',
            unsafe_allow_html=True,
        )
        st.plotly_chart(area_chart(result), use_container_width=True)
        for dim, vals in ranked:
            p = vals["percentile"]
            share = p if p >= 50 else 100 - p
            direction = "higher" if p >= 50 else "lower"
            st.markdown(
                f"- **{AREA_META[dim][1]}**: {level_words(p)} "
                f"(`{direction} than ~{share}% of surveyed students`)"
            )
        st.markdown("</div>", unsafe_allow_html=True)
