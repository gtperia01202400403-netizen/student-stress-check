"""Student Stress Check: Rooted Clarity — Unified Botanical Experience.
Run from project root: streamlit run app/app.py
"""
import base64
import json
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.insights import load_insights  # noqa: E402
from src.scoring import load_reference, score_answers  # noqa: E402

st.set_page_config(
    page_title="Student Stress Check",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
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

        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        .stMainBlockContainer {
            position: relative;
            z-index: 2;
        }

        /* Hide default Streamlit header & sidebar toggle for a clean top bar */
        header[data-testid="stHeader"] {
            background: transparent;
        }
        section[data-testid="stSidebar"] {
            display: none;
        }

        /* Centered Opening Sanctuary Card */
        .opening-sanctuary {
            background: linear-gradient(180deg, #FFFFFF 0%, #F2F8F4 65%, #E7F3EC 100%);
            border: 1px solid #DCE6DF;
            border-radius: 26px;
            padding: 2.75rem 2.25rem 2.35rem 2.25rem;
            margin: 0.5rem auto 1.35rem auto;
            max-width: 780px;
            text-align: center;
            box-shadow: 0 12px 32px rgba(27, 67, 50, 0.05);
        }

        .hero-badge {
            display: inline-block;
            background-color: #E9F5EE;
            color: #2D6A4F;
            font-size: 0.76rem;
            font-weight: 600;
            padding: 5px 14px;
            border-radius: 999px;
            margin-top: 0.75rem;
            margin-bottom: 0.75rem;
        }

        .sage-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 1.45rem 1.65rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(27, 42, 36, 0.03);
        }

        .kpi-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 1.15rem 1.3rem;
            box-shadow: 0 3px 12px rgba(27, 42, 36, 0.03);
        }

        .sage-callout {
            background-color: #E9F5EE;
            border-left: 4px solid #2D6A4F;
            border-radius: 10px;
            padding: 0.95rem 1.15rem;
            margin-top: 0.75rem;
            color: #1B2A24;
        }

        /* Tactile 1-5 Likert pills */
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

        /* Primary forest-green buttons */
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

        /* Secondary buttons */
        div.stButton > button[kind="secondary"] {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            color: #1B2A24;
            border-radius: 999px;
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

AREA_LABELS = {
    "exam_sleep": "Exams & Sleep",
    "study_difficulty": "Academic Workload",
    "financial": "Financial Well-Being",
    "social": "Campus & Social",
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


@st.cache_data
def get_insights() -> dict:
    return load_insights()


ref = get_reference()
insights = get_insights()
ITEM_KEYS = [f"q{i}" for i in range(1, 16)]
TREE_URI = get_oak_tree_data_uri()

# Session state:
# active_view: "welcome" | "wizard" | "results" | "insights" | "about"
if "active_view" not in st.session_state:
    st.session_state.active_view = "welcome"
if "wizard_step" not in st.session_state:
    st.session_state.wizard_step = 0


def go_to(view: str) -> None:
    st.session_state.active_view = view
    if view == "wizard":
        st.session_state.wizard_step = 0


def load_sample_and_view_results(group: str) -> None:
    for i, value in enumerate(ref["centroids"][group], start=1):
        st.session_state[f"q{i}"] = CHOICES[int(round(value)) - 1]
    st.session_state.active_view = "results"


def reset_all() -> None:
    for key in ITEM_KEYS:
        st.session_state[key] = None
    st.session_state.active_view = "welcome"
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


# ==============================================================================
# TOP NAVIGATION HEADER (Left: Brand | Right: Check-In, Campus Insights, About)
# ==============================================================================
hdr_left, hdr_mid, hdr_nav1, hdr_nav2, hdr_nav3, hdr_part = st.columns([2.4, 1.0, 1.35, 1.25, 0.95, 1.05])

with hdr_left:
    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:10px; padding-top:2px;">
            <div style="width:38px; height:38px; border-radius:50%; background:#E9F5EE; border:1px solid #DCE6DF;
                        display:flex; align-items:center; justify-content:center; overflow:hidden; flex-shrink:0;">
                <img src="{TREE_URI}" style="width:30px; height:30px; object-fit:contain;" alt="Oak"/>
            </div>
            <div>
                <div style="font-family:'Plus Jakarta Sans',sans-serif; font-weight:700; font-size:1rem; color:#1B2A24; line-height:1.15;">
                    Student Stress Check
                </div>
                <div style="font-size:0.74rem; color:#52665D;">Rooted Clarity Observatory</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with hdr_nav1:
    is_check = st.session_state.active_view in ("welcome", "wizard", "results")
    st.button(
        "Begin Check-In",
        type="primary" if is_check else "secondary",
        on_click=go_to,
        args=("wizard" if st.session_state.active_view == "welcome" else st.session_state.active_view,),
        use_container_width=True,
    )

with hdr_nav2:
    st.button(
        "Campus Insights",
        type="primary" if st.session_state.active_view == "insights" else "secondary",
        on_click=go_to,
        args=("insights",),
        use_container_width=True,
    )

with hdr_nav3:
    st.button(
        "About",
        type="primary" if st.session_state.active_view == "about" else "secondary",
        on_click=go_to,
        args=("about",),
        use_container_width=True,
    )

with hdr_part:
    particles_on = st.toggle("🌿 Leaves", value=True)

inject_botanical_ui(enable_particles=particles_on)
st.markdown("<hr style='border:none; border-top:1px solid #DCE6DF; margin:0.5rem 0 1.1rem 0;'>", unsafe_allow_html=True)

# Group items into 4 steps
dim_keys = list(ref["dimensions"].keys())
step_groups = []
assigned = set()
for d in dim_keys:
    nums = [int(q[1:]) for q in ref["dimensions"][d]]
    assigned.update(nums)
    step_groups.append((d, nums))
leftover = [n for n in range(1, 16) if n not in assigned]
if leftover:
    step_groups[-1][1].extend(leftover)


# ==============================================================================
# VIEW 1: OPENING SCREEN (Tree on Top -> Hook Below -> Begin Check-In CTA)
# ==============================================================================
if st.session_state.active_view == "welcome":
    st.markdown(
        f"""
        <div class="opening-sanctuary">
            <img src="{TREE_URI}" style="width:215px; height:auto; margin:0 auto; display:block;" alt="Oak Tree Logo"/>
            <div>
                <span class="hero-badge">🌿 2-Minute Guided Check-In &nbsp;•&nbsp; No Login Required</span>
            </div>
            <h1 style="margin:0.25rem auto 0.75rem auto; max-width:620px; font-family:'Plus Jakarta Sans',sans-serif; font-size:2.15rem; line-height:1.25; color:#1B2A24;">
                Understand what’s weighing on your semester—and where you stand among your peers.
            </h1>
            <p style="margin:0 auto 0.5rem auto; max-width:560px; font-size:1rem; color:#52665D; line-height:1.65;">
                A quiet, structured reflection calibrated against <strong>{ref['n_respondents']} university student profiles</strong>.
                Answer 15 short statements across four wellness domains—private by design, never saved.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, cta_center, _ = st.columns([1.6, 1.8, 1.6])
    with cta_center:
        st.button("Begin Your 2-Minute Check-In →", type="primary", on_click=go_to, args=("wizard",), use_container_width=True)

    st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)
    _, sub_center, _ = st.columns([0.8, 3.4, 0.8])
    with sub_center:
        st.markdown(
            "<div style='text-align:center; font-size:0.84rem; color:#52665D; margin-bottom:0.5rem;'>"
            "Or preview how a typical student cluster looks right away:"
            "</div>",
            unsafe_allow_html=True,
        )
        p1, p2, p3 = st.columns(3)
        p1.button("🌿 Low Stress Sample", on_click=load_sample_and_view_results, args=("Lower",), use_container_width=True)
        p2.button("🍂 Moderate Sample", on_click=load_sample_and_view_results, args=("Moderate",), use_container_width=True)
        p3.button("🌺 High Stress Sample", on_click=load_sample_and_view_results, args=("Higher",), use_container_width=True)


# ==============================================================================
# VIEW 2: GUIDED 4-STEP QUESTIONS
# ==============================================================================
elif st.session_state.active_view == "wizard":
    cur_idx = st.session_state.wizard_step
    dim_key, q_numbers = step_groups[cur_idx]
    kicker, step_title, step_desc = AREA_META[dim_key]

    answers = [st.session_state.get(k) for k in ITEM_KEYS]
    answered_total = sum(a is not None for a in answers)

    _, center_col, _ = st.columns([0.6, 2.8, 0.6])
    with center_col:
        st.progress(answered_total / 15, text=f"Progress: {answered_total} of 15 statements answered")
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
            st.caption("Please select an option for each statement above to continue.")

        b_back, _, b_next = st.columns([1.1, 1.4, 1.3])
        with b_back:
            if cur_idx == 0:
                st.button("← Back to Home", on_click=go_to, args=("welcome",), use_container_width=True)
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
                    st.session_state.active_view = "results"
                    st.rerun()


# ==============================================================================
# VIEW 3: PERSONAL STRESS PROFILE & COHORT COMPARISON
# ==============================================================================
elif st.session_state.active_view == "results":
    answers = [st.session_state.get(k) for k in ITEM_KEYS]
    if any(a is None for a in answers):
        st.session_state.active_view = "wizard"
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

        act1, act2, act3 = st.columns(3)
        with act1:
            st.button("✎ Edit Answers", on_click=go_to, args=("wizard",), use_container_width=True)
        with act2:
            st.button("📊 Campus Insights", on_click=go_to, args=("insights",), use_container_width=True)
        with act3:
            st.download_button(
                label="📥 Export JSON",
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


# ==============================================================================
# VIEW 4: CAMPUS INSIGHTS (Directly Accessible from Top-Right Nav)
# ==============================================================================
elif st.session_state.active_view == "insights":
    n_total = ref["n_respondents"]
    higher_pct = int(round((ref["group_sizes"]["Higher"] / n_total) * 100))
    mod_pct = int(round((ref["group_sizes"]["Moderate"] / n_total) * 100))
    low_pct = 100 - higher_pct - mod_pct

    st.markdown(
        f"""
        <div class="sage-card" style="display:flex; align-items:center; justify-content:space-between; gap:1.5rem;">
            <div>
                <span class="hero-badge" style="margin-top:0;">📊 Cohort Observatory &nbsp;•&nbsp; N = {n_total} Students</span>
                <h2 style="margin:0.2rem 0 0.35rem 0; font-family:'Plus Jakarta Sans',sans-serif; color:#1B2A24;">
                    Campus Stress Insights
                </h2>
                <p style="margin:0; font-size:0.93rem; color:#52665D; line-height:1.6;">
                    Aggregated patterns across {n_total} surveyed university students showing where academic pressure concentrates.
                </p>
            </div>
            <img src="{TREE_URI}" style="width:120px; height:auto; flex-shrink:0;" alt="Oak"/>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(
        f'<div class="kpi-card"><div style="font-size:0.74rem; font-weight:700; color:#52665D; text-transform:uppercase;">Sample Size</div>'
        f'<div style="font-size:2rem; font-weight:700; color:#1B2A24; margin:4px 0;">{n_total}</div>'
        f'<div style="font-size:0.82rem; color:#52665D;">Surveyed university students</div></div>',
        unsafe_allow_html=True,
    )
    k2.markdown(
        f'<div class="kpi-card"><div style="font-size:0.74rem; font-weight:700; color:#52665D; text-transform:uppercase;">Higher Stress Group</div>'
        f'<div style="font-size:2rem; font-weight:700; color:#C84B31; margin:4px 0;">{higher_pct}%</div>'
        f'<div style="font-size:0.82rem; color:#52665D;">Multi-domain stress elevation</div></div>',
        unsafe_allow_html=True,
    )
    k3.markdown(
        '<div class="kpi-card"><div style="font-size:0.74rem; font-weight:700; color:#52665D; text-transform:uppercase;">Top Stressor</div>'
        '<div style="font-size:1.5rem; font-weight:700; color:#2D6A4F; margin:8px 0;">Exams &amp; Sleep</div>'
        '<div style="font-size:0.82rem; color:#52665D;">Highest mean cohort score</div></div>',
        unsafe_allow_html=True,
    )
    k4.markdown(
        '<div class="kpi-card"><div style="font-size:0.74rem; font-weight:700; color:#52665D; text-transform:uppercase;">Cluster Model</div>'
        '<div style="font-size:2rem; font-weight:700; color:#D97706; margin:4px 0;">k = 3</div>'
        '<div style="font-size:0.82rem; color:#52665D;">Lower, Moderate &amp; Higher</div></div>',
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:0.85rem;'></div>", unsafe_allow_html=True)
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
                y=["All Students"], x=[pct], name=grp, orientation="h", marker_color=col,
                text=f"{grp.split()[0]} {pct}%", textposition="inside", textfont=dict(color="#FFFFFF", size=12),
            )
        fig_dist.update_layout(
            barmode="stack", height=180, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FFFFFF",
            margin=dict(l=10, r=10, t=10, b=30), xaxis=dict(range=[0, 100], title="Percentage of Cohort (%)"),
            legend=dict(orientation="h", y=-0.35),
        )
        st.plotly_chart(fig_dist, use_container_width=True)
        st.markdown(
            f'<div class="sage-callout" style="font-size:0.88rem;"><strong>Key Takeaway:</strong> Roughly <strong>{mod_pct + higher_pct}%</strong> of surveyed students belong to either the Moderate ({mod_pct}%) or Higher ({higher_pct}%) stress clusters.</div></div>',
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown('<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">Cluster Centroids by Dimension</h4>', unsafe_allow_html=True)
        dim_items = list(ref["dimensions"].items())
        dim_names = [AREA_LABELS[d] for d, _ in dim_items]
        fig_cent = go.Figure()
        for grp, col in [("Lower", "#2D6A4F"), ("Moderate", "#D97706"), ("Higher", "#C84B31")]:
            c_vals = ref["centroids"][grp]
            means = [sum(c_vals[int(q[1:]) - 1] for q in q_list) / len(q_list) for _, q_list in dim_items]
            fig_cent.add_bar(x=dim_names, y=means, name=f"{grp} Group", marker_color=col)

        fig_cent.update_layout(
            barmode="group", height=230, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FFFFFF",
            yaxis=dict(range=[1, 5], title="Mean Score (1–5)", gridcolor="#E5ECE8"),
            margin=dict(l=10, r=10, t=10, b=30), legend=dict(orientation="h", y=-0.28),
        )
        st.plotly_chart(fig_cent, use_container_width=True)
        st.markdown(
            '<div class="sage-callout" style="font-size:0.88rem;"><strong>Key Takeaway:</strong> <em>Moderate</em> stress students show elevated exam and study strain while maintaining lower financial and social pressure.</div></div>',
            unsafe_allow_html=True,
        )


# ==============================================================================
# VIEW 5: ABOUT / METHODOLOGY & ETHICS (Directly Accessible from Top-Right Nav)
# ==============================================================================
elif st.session_state.active_view == "about":
    _, center_col, _ = st.columns([0.5, 3.0, 0.5])
    with center_col:
        st.markdown(
            f"""
            <div class="sage-card" style="display:flex; align-items:center; justify-content:space-between; gap:1.5rem;">
                <div>
                    <span class="hero-badge" style="margin-top:0;">📘 Methodology &amp; Research Ethics</span>
                    <h2 style="margin:0.2rem 0 0.35rem 0; font-family:'Plus Jakarta Sans',sans-serif; color:#1B2A24;">
                        About Student Stress Check
                    </h2>
                    <p style="margin:0; font-size:0.93rem; color:#52665D; line-height:1.6;">
                        How responses are scored, how cohort clusters are formed, and how your privacy is protected.
                    </p>
                </div>
                <img src="{TREE_URI}" style="width:120px; height:auto; flex-shrink:0;" alt="Oak"/>
            </div>

            <div class="sage-card" style="line-height:1.65;">
                <h4 style="margin-top:0; color:#1B4332;">1. Scoring &amp; Clustering Methodology</h4>
                <p>
                    Each of the 15 statements is rated from <strong>1 (Never)</strong> to <strong>5 (Always)</strong>.
                    Your 15-item response vector is compared via Euclidean distance against three K-Means cluster
                    centroids (<strong>Lower</strong>, <strong>Moderate</strong>, and <strong>Higher</strong>) validated
                    across <strong>{ref['n_respondents']} university students</strong>.
                </p>
                <div class="sage-callout" style="font-size:0.88rem;">
                    <strong>Dataset Source:</strong> Hussen, F. M., Ibrahim, H. M., &amp; Nafea, A. A. (2026).
                    <em>Student Psychological Stress Survey Dataset (University of Anbar, Iraq)</em>, Version 2. Mendeley Data.
                    <a href="https://doi.org/10.17632/428whwsk6c.2" target="_blank">DOI: 10.17632/428whwsk6c.2</a>
                </div>
            </div>

            <div class="sage-card" style="line-height:1.65;">
                <h4 style="margin-top:0; color:#1B4332;">2. Privacy &amp; Clinical Boundaries</h4>
                <ul>
                    <li><strong>Zero Data Storage:</strong> All calculations run transiently in memory. Nothing is saved or sent to any server.</li>
                    <li><strong>Non-Diagnostic Tool:</strong> Results reflect statistical similarity to a university survey sample and are not a medical or psychological diagnosis.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">3. Psychometric Variable Dictionary</h4>', unsafe_allow_html=True)
        dict_df = pd.DataFrame(
            [
                {"Dimension": "Exams & Sleep", "Items": "Q1, Q2, Q15", "Construct Measured": "Exam anxiety and academic sleep-onset disturbance"},
                {"Dimension": "Academic Workload", "Items": "Q3, Q4, Q7, Q8", "Construct Measured": "Lecture focus, curriculum difficulty, and project overload"},
                {"Dimension": "Financial Well-Being", "Items": "Q9, Q10", "Construct Measured": "Psychological and academic impact of tuition/living costs"},
                {"Dimension": "Campus & Social", "Items": "Q11, Q12, Q13", "Construct Measured": "Peer isolation, friendship building, and faculty stress"},
                {"Dimension": "Mood Regulation", "Items": "Q5, Q6, Q14", "Construct Measured": "Irritability, exam-period mood shifts, and motivation"},
            ]
        )
        st.dataframe(dict_df, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)
