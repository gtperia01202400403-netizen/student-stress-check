"""Student Stress Check: calm botanical self-assessment & cohort comparison.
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
    initial_sidebar_state="collapsed",
)


def get_oak_tree_data_uri() -> str:
    """Builds a base64 SVG data URI so Streamlit never strips SVG paths."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" width="260" height="220">
      <!-- Grassy mound & soft shadow -->
      <ellipse cx="130" cy="198" rx="108" ry="14" fill="#65A30D"/>
      <ellipse cx="130" cy="196" rx="92" ry="10" fill="#84CC16"/>
      <ellipse cx="122" cy="195" rx="58" ry="6" fill="#3F6212" opacity="0.35"/>

      <!-- Spreading roots & textured brown trunk -->
      <path d="M116 194 C118 162, 118 134, 112 104 L76 76 L84 68 L118 94 L126 56 L136 56 L138 94 L176 66 L184 74 L144 106 C140 134, 142 162, 146 194 Z" fill="#6B4423"/>
      <path d="M116 192 C98 193, 82 196, 68 199 C86 198, 102 197, 118 196 Z" fill="#5C3A1D"/>
      <path d="M144 192 C164 193, 180 196, 194 199 C176 198, 158 197, 142 196 Z" fill="#5C3A1D"/>
      <path d="M126 194 L118 201 L126 197 L134 202 L138 195 Z" fill="#4A2E16"/>
      <!-- Bark texture lines -->
      <path d="M124 115 C125 142, 124 168, 122 190 M133 110 C132 140, 134 166, 136 190" stroke="#4A2E16" stroke-width="2.5" stroke-linecap="round" fill="none"/>
      <path d="M115 98 L92 84 M142 98 L168 82" stroke="#4A2E16" stroke-width="3" stroke-linecap="round" fill="none"/>

      <!-- Deep forest back foliage clusters -->
      <circle cx="72" cy="108" r="34" fill="#3F7D20"/>
      <circle cx="188" cy="108" r="34" fill="#3F7D20"/>
      <circle cx="96" cy="76" r="38" fill="#3F7D20"/>
      <circle cx="164" cy="76" r="38" fill="#3F7D20"/>
      <circle cx="130" cy="56" r="40" fill="#3F7D20"/>

      <!-- Mid lush botanical green canopy -->
      <circle cx="62" cy="98" r="28" fill="#55A630"/>
      <circle cx="198" cy="98" r="28" fill="#55A630"/>
      <circle cx="88" cy="96" r="32" fill="#55A630"/>
      <circle cx="172" cy="96" r="32" fill="#55A630"/>
      <circle cx="130" cy="84" r="38" fill="#55A630"/>
      <circle cx="106" cy="54" r="30" fill="#55A630"/>
      <circle cx="154" cy="54" r="30" fill="#55A630"/>

      <!-- Sunlit lime-sage leaf highlights -->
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
    encoded = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def inject_botanical_ui(enable_particles: bool = True) -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        /* Soft warm alabaster background */
        .stApp {
            background-color: #F6F9F7;
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        /* Keep all Streamlit content cleanly ABOVE the background particle canvas */
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        .stMainBlockContainer {
            position: relative;
            z-index: 2;
        }

        /* Hide default Streamlit top header bar for clean custom navbar */
        header[data-testid="stHeader"] {
            background: transparent;
        }

        /* Top Navigation Bar matching mockup */
        .top-navbar {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 0.85rem 1.35rem;
            margin-bottom: 1.1rem;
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
            width: 40px;
            height: 40px;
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

        /* Hero banner matching mockup */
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
            display: inline-block;
            background-color: #E9F5EE;
            color: #2D6A4F;
            font-size: 0.76rem;
            font-weight: 600;
            padding: 4px 12px;
            border-radius: 999px;
            margin-bottom: 0.65rem;
        }

        /* White cards with soft sage borders */
        .sage-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 1.35rem 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 3px 12px rgba(27, 42, 36, 0.03);
        }

        .sage-callout {
            background-color: #E9F5EE;
            border-left: 4px solid #2D6A4F;
            border-radius: 10px;
            padding: 0.9rem 1.1rem;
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

        /* Clean pill buttons */
        div.stButton > button {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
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
                canvas.style.width = '100vw';
                canvas.style.height = '100vh';
                canvas.style.pointerEvents = 'none';
                /* z-index: 1 sits on top of .stApp background (#F6F9F7) but BEHIND .stMainBlockContainer (z-index: 2) */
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
                const particles = Array.from({ length: 26 }, () => ({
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


# --- Survey Logic & Cohort Reference ---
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

AREA_TITLES = {
    "exam_sleep": "1. Exams & Sleep",
    "study_difficulty": "2. Academic Workload & Focus",
    "financial": "3. Financial Well-Being",
    "social": "4. Campus & Social Connection",
}
AREA_NAMES = {k: v.split(". ", 1)[1] for k, v in AREA_TITLES.items()}

GROUP_BADGE_STYLES = {
    "Lower": ("#E9F5EE", "#2D6A4F", "Low Stress"),
    "Moderate": ("#FEF3C7", "#D97706", "Moderate Stress"),
    "Higher": ("#FEE2E2", "#C84B31", "High Stress"),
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


def fill_example(group: str) -> None:
    for i, value in enumerate(ref["centroids"][group], start=1):
        st.session_state[f"q{i}"] = CHOICES[int(round(value)) - 1]


def clear_answers() -> None:
    for key in ITEM_KEYS:
        st.session_state[key] = None


def level_words(percentile: int) -> str:
    if percentile >= 67:
        return "higher than most students"
    if percentile <= 33:
        return "lower than most students"
    return "around the student average"


def area_chart(result: dict) -> go.Figure:
    names = [AREA_NAMES[d] for d in result["dimensions"]]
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
        height=280,
        bargap=0.36,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=10, b=35),
        legend=dict(orientation="h", y=-0.22, font=dict(color="#1B2A24")),
    )
    return fig


# --- Top Brand & Navigation Header ---
st.markdown(
    f"""
    <div class="top-navbar">
        <div class="brand-wrap">
            <div class="brand-icon-circle">
                <img src="{TREE_URI}" style="width:32px; height:32px; object-fit:contain;" alt="Tree icon"/>
            </div>
            <div>
                <div style="font-family:'Plus Jakarta Sans',sans-serif; font-weight:700; font-size:1.05rem; color:#1B2A24;">
                    Student Stress Check <span class="academic-pill">Academic</span>
                </div>
                <div style="font-size:0.78rem; color:#52665D;">
                    University Psychometric &amp; Cohort Observatory
                </div>
            </div>
        </div>
        <div style="font-size:0.82rem; color:#52665D;">
            Use the left sidebar arrow (<strong>&gt;</strong>) to switch between <strong>Self-Assessment</strong>, <strong>Campus Insights</strong>, and <strong>About</strong>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Utility controls bar matching mockup
u1, u2, u3, u4, u5 = st.columns([1.2, 1.3, 1.3, 1.3, 1.1])
with u1:
    particles_on = st.toggle("🌿 Particles", value=True)
u2.button("Preview Low Profile", on_click=fill_example, args=("Lower",), use_container_width=True)
u3.button("Preview Moderate Profile", on_click=fill_example, args=("Moderate",), use_container_width=True)
u4.button("Preview High Profile", on_click=fill_example, args=("Higher",), use_container_width=True)
u5.button("↺ Reset Form", on_click=clear_answers, use_container_width=True)

inject_botanical_ui(enable_particles=particles_on)

# --- Hero Banner with Full Oak Tree Illustration ---
st.markdown(
    f"""
    <div class="botanical-hero">
        <div style="max-width: 640px;">
            <span class="hero-badge">15-Item Psychometric Inventory &nbsp;•&nbsp; Client-Side &amp; Private</span>
            <h1 style="margin:0 0 0.45rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2rem; color:#1B2A24;">
                Student Stress Self-Assessment
            </h1>
            <p style="margin:0; font-size:0.95rem; color:#52665D; line-height:1.6;">
                Take a quiet moment to reflect on your experiences across four academic and wellness domains,
                and see how your profile compares with <strong>{ref['n_respondents']} surveyed university students</strong>.
            </p>
        </div>
        <div style="flex-shrink:0;">
            <img src="{TREE_URI}" style="width:185px; height:auto; display:block;" alt="Botanical Oak Tree"/>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Main Two-Column Workspace (62% Questionnaire | 38% Live Stress Profile) ---
answers = [st.session_state.get(k) for k in ITEM_KEYS]
answered = sum(a is not None for a in answers)
pct_done = int((answered / 15) * 100)

left_col, right_col = st.columns([1.58, 1], gap="large")

with left_col:
    st.markdown(
        f"""
        <div class="sage-card" style="padding-bottom:0.85rem;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.35rem;">
                <span style="font-weight:700; font-size:0.95rem; color:#1B2A24;">
                    {answered} of 15 Questions Answered
                    <span style="background:#E9F5EE; color:#2D6A4F; font-size:0.75rem; padding:2px 8px; border-radius:999px; margin-left:6px;">
                        {pct_done}%
                    </span>
                </span>
                <span style="font-size:0.8rem; color:#52665D;">Takes ~2 minutes</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(answered / 15)

    sections = [(AREA_TITLES[d], [int(q[1:]) for q in items]) for d, items in ref["dimensions"].items()]
    grouped = {n for _, nums in sections for n in nums}
    sections.append(("5. Emotional & Mood Regulation", [n for n in range(1, 16) if n not in grouped]))

    for title, numbers in sections:
        st.markdown(f'<div class="sage-card"><h4 style="margin-top:0; color:#1B4332;">{title}</h4>', unsafe_allow_html=True)
        for n in numbers:
            st.markdown(f"**{n}.** {QUESTIONS[n - 1]}")
            st.pills(
                label=f"Question {n}",
                options=CHOICES,
                selection_mode="single",
                key=f"q{n}",
                label_visibility="collapsed",
            )
        st.markdown("</div>", unsafe_allow_html=True)

with right_col:
    if answered < 15:
        st.markdown(
            f"""
            <div class="sage-card">
                <div style="font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#52665D;">
                    LIVE STRESS PROFILE
                </div>
                <h3 style="margin:0.2rem 0 0.6rem 0; color:#1B2A24;">Composite Summary</h3>
                <p style="color:#52665D; font-size:0.92rem; line-height:1.6;">
                    Answer all <strong>15 statements</strong> on the left—or tap one of the
                    <strong>Preview Profile</strong> buttons above—to compute your composite index,
                    cohort percentile, and dimension breakdown.
                </p>
                <div class="sage-callout" style="font-size:0.85rem;">
                    <strong>Privacy &amp; Ethics:</strong> Not a medical or psychological diagnosis. Your answers stay
                    strictly in your browser session and are never saved.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        numeric_answers = [CHOICES.index(a) + 1 for a in answers]
        result = score_answers(numeric_answers, ref)
        composite_score = int(round(((sum(numeric_answers) / 15 - 1) / 4) * 100))
        ranked = sorted(result["dimensions"].items(), key=lambda kv: kv[1]["percentile"], reverse=True)
        top_percentile = ranked[0][1]["percentile"]
        pill_bg, pill_fg, pill_label = GROUP_BADGE_STYLES[result["group"]]

        st.markdown(
            f"""
            <div class="sage-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div>
                        <div style="font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#52665D;">
                            LIVE STRESS PROFILE
                        </div>
                        <h3 style="margin:0.15rem 0 0 0; color:#1B2A24;">Composite Summary</h3>
                    </div>
                    <span style="background:{pill_bg}; color:{pill_fg}; font-size:0.78rem; font-weight:700; padding:4px 11px; border-radius:999px;">
                        {pill_label}
                    </span>
                </div>
                <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-top:1rem; padding-bottom:0.85rem; border-bottom:1px solid #DCE6DF;">
                    <div>
                        <span style="font-size:2.4rem; font-weight:700; color:#1B2A24; line-height:1;">{composite_score}</span>
                        <span style="font-size:0.95rem; color:#52665D;">/ 100 index</span>
                        <div style="font-size:0.8rem; color:#52665D; margin-top:4px;">
                            Item mean: {sum(numeric_answers)/15:.2f} / 5.00 ({answered}/15 items)
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <span style="background:#E9F5EE; color:#2D6A4F; font-size:0.78rem; font-weight:600; padding:3px 9px; border-radius:999px;">
                            {top_percentile}th peak percentile
                        </span>
                        <div style="font-size:0.78rem; color:#52665D; margin-top:4px;">
                            vs. N = {ref['n_respondents']} cohort
                        </div>
                    </div>
                </div>
                <p style="color:#1B2A24; font-size:0.9rem; line-height:1.55; margin-top:0.85rem; margin-bottom:0;">
                    {GROUP_TEXT[result['group']]}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sage-card"><div style="font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#2D6A4F; margin-bottom:0.4rem;">Dimension Breakdown</div>', unsafe_allow_html=True)
        st.plotly_chart(area_chart(result), use_container_width=True)
        for dim, vals in ranked:
            p = vals["percentile"]
            share = p if p >= 50 else 100 - p
            direction = "higher" if p >= 50 else "lower"
            st.markdown(
                f"- **{AREA_NAMES[dim]}**: {level_words(p)} "
                f"({direction} than ~{share}% of students)"
            )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="sage-card">
                <div style="font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#2D6A4F;">
                    Restorative Next Steps
                </div>
                <div class="sage-callout" style="font-size:0.86rem; line-height:1.55;">
                    • Connect with your campus guidance counselor or student wellness center.<br>
                    • Share how you are feeling with a trusted friend, family member, or mentor.<br>
                    • If you ever feel unsafe or overwhelmed, contact your local crisis line right away.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        export_data = json.dumps(result, indent=2)
        st.download_button(
            label="📥 Export Summary (.JSON)",
            data=export_data,
            file_name="student_stress_summary.json",
            mime="application/json",
            use_container_width=True,
        )
