"""Student Stress Check: calm botanical self-assessment & cohort comparison.
Self-contained UI (no external theme module required).
"""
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
)

# --- 1. Embedded Botanical Theme & Floating Blossom/Leaf Particles ---
def inject_botanical_ui(enable_particles: bool = True) -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        .stApp {
            background-color: #F6F9F7;
            background-image:
                radial-gradient(circle at 12% 15%, rgba(216, 243, 220, 0.55) 0%, transparent 45%),
                radial-gradient(circle at 88% 82%, rgba(251, 207, 232, 0.32) 0%, transparent 42%);
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        section[data-testid="stSidebar"] {
            background-color: #EFF5F1;
            border-right: 1px solid #DCE6DF;
        }

        .botanical-hero {
            background: linear-gradient(135deg, #FFFFFF 0%, #E9F5EE 100%);
            border: 1px solid #DCE6DF;
            border-radius: 18px;
            padding: 1.5rem 1.8rem;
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
                canvas.style.width = '100vw';
                canvas.style.height = '100vh';
                canvas.style.pointerEvents = 'none';
                canvas.style.zIndex = '9999';
                parentDoc.body.appendChild(canvas);

                const ctx = canvas.getContext('2d');
                let w = canvas.width = window.parent.innerWidth;
                let h = canvas.height = window.parent.innerHeight;

                window.parent.addEventListener('resize', () => {
                    w = canvas.width = window.parent.innerWidth;
                    h = canvas.height = window.parent.innerHeight;
                });

                const colors = ['#F9A8D4', '#FBCFE8', '#95D5B2', '#74C69D', '#F472B6'];
                const particles = Array.from({ length: 34 }, () => ({
                    x: Math.random() * w,
                    y: Math.random() * h,
                    r: 4 + Math.random() * 4.5,
                    vx: 0.25 + Math.random() * 0.45,
                    vy: 0.35 + Math.random() * 0.55,
                    angle: Math.random() * Math.PI * 2,
                    spin: (Math.random() - 0.5) * 0.025,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    isPetal: Math.random() > 0.35
                }));

                function draw() {
                    if (!parentDoc.getElementById('botanical-particle-canvas')) return;
                    ctx.clearRect(0, 0, w, h);
                    for (const p of particles) {
                        p.x += p.vx + Math.sin(p.angle) * 0.3;
                        p.y += p.vy;
                        p.angle += p.spin;

                        if (p.y > h + 15) { p.y = -15; p.x = Math.random() * w; }
                        if (p.x > w + 15) { p.x = -15; }

                        ctx.save();
                        ctx.translate(p.x, p.y);
                        ctx.rotate(p.angle);
                        ctx.globalAlpha = 0.65;
                        ctx.fillStyle = p.color;
                        ctx.beginPath();
                        if (p.isPetal) {
                            ctx.ellipse(0, 0, p.r * 1.25, p.r * 0.78, 0, 0, Math.PI * 2);
                        } else {
                            ctx.ellipse(0, 0, p.r * 1.55, p.r * 0.55, 0.4, 0, Math.PI * 2);
                        }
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


def render_hero_banner(n_respondents: int) -> None:
    tree_svg = """
    <svg width="175" height="175" viewBox="0 0 220 220" fill="none" xmlns="http://www.w3.org/2000/svg">
      <!-- Ground shadow & fallen blossoms -->
      <ellipse cx="110" cy="202" rx="84" ry="7" fill="#D8F3DC"/>
      <circle cx="56" cy="201" r="3.2" fill="#F472B6"/>
      <circle cx="74" cy="203" r="2.6" fill="#52B788"/>
      <circle cx="92" cy="200" r="3" fill="#F9A8D4"/>
      <circle cx="128" cy="202" r="3.2" fill="#F9A8D4"/>
      <circle cx="146" cy="200" r="2.6" fill="#74C69D"/>
      <circle cx="164" cy="203" r="3" fill="#F472B6"/>

      <!-- Trunk & spreading branches -->
      <path d="M103 202 C104 162, 105 135, 100 105 L74 82 M108 122 L140 86 M111 202 C112 160, 114 132, 118 103"
            stroke="#5C4033" stroke-width="10" stroke-linecap="round"/>
      <path d="M100 105 L68 74 M114 110 L148 78 M109 98 L108 62 M86 92 L62 96 M128 94 L156 96"
            stroke="#5C4033" stroke-width="5" stroke-linecap="round"/>

      <!-- Full layered sage & emerald canopy -->
      <circle cx="110" cy="78" r="62" fill="#2D6A4F"/>
      <circle cx="70" cy="92" r="40" fill="#40916C"/>
      <circle cx="150" cy="92" r="40" fill="#40916C"/>
      <circle cx="90" cy="54" r="38" fill="#52B788"/>
      <circle cx="132" cy="56" r="36" fill="#52B788"/>
      <circle cx="110" cy="84" r="44" fill="#74C69D" fill-opacity="0.65"/>
      <circle cx="82" cy="76" r="28" fill="#95D5B2" fill-opacity="0.5"/>
      <circle cx="138" cy="78" r="28" fill="#95D5B2" fill-opacity="0.5"/>

      <!-- Pink blossoms across canopy -->
      <g fill="#FBCFE8">
        <circle cx="74" cy="68" r="5"/><circle cx="104" cy="42" r="5.5"/><circle cx="138" cy="64" r="5"/>
        <circle cx="58" cy="98" r="4.8"/><circle cx="122" cy="92" r="5.2"/><circle cx="156" cy="96" r="4.8"/>
        <circle cx="94" cy="82" r="5"/><circle cx="116" cy="66" r="4.5"/><circle cx="82" cy="108" r="4.5"/>
        <circle cx="142" cy="108" r="4.5"/><circle cx="108" cy="104" r="4.5"/><circle cx="126" cy="44" r="4.5"/>
      </g>
      <g fill="#EC4899">
        <circle cx="74" cy="68" r="1.8"/><circle cx="104" cy="42" r="2"/><circle cx="138" cy="64" r="1.8"/>
        <circle cx="58" cy="98" r="1.7"/><circle cx="122" cy="92" r="1.9"/><circle cx="156" cy="96" r="1.7"/>
        <circle cx="94" cy="82" r="1.8"/><circle cx="116" cy="66" r="1.6"/><circle cx="82" cy="108" r="1.6"/>
        <circle cx="142" cy="108" r="1.6"/><circle cx="108" cy="104" r="1.6"/><circle cx="126" cy="44" r="1.6"/>
      </g>

      <!-- Drifting petals & leaves around tree -->
      <ellipse cx="34" cy="132" rx="4.5" ry="2.5" transform="rotate(-25 34 132)" fill="#F9A8D4"/>
      <ellipse cx="184" cy="126" rx="4.5" ry="2.5" transform="rotate(30 184 126)" fill="#F9A8D4"/>
      <ellipse cx="174" cy="158" rx="4" ry="2.2" transform="rotate(-15 174 158)" fill="#74C69D"/>
      <ellipse cx="44" cy="164" rx="4" ry="2.2" transform="rotate(20 44 164)" fill="#95D5B2"/>
      <ellipse cx="158" cy="176" rx="3.8" ry="2" transform="rotate(35 158 176)" fill="#FBCFE8"/>
      <ellipse cx="62" cy="180" rx="3.8" ry="2" transform="rotate(-30 62 180)" fill="#F9A8D4"/>
    </svg>
    """
    st.markdown(
        f"""
        <div class="botanical-hero">
            <div>
                <div class="botanical-kicker">🌿 University Wellness & Psychometric Observatory</div>
                <h1 style="margin:0 0 0.4rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2.1rem; color:#1B4332;">
                    Student Stress Check
                </h1>
                <p style="margin:0; font-size:0.96rem; color:#52665D; line-height:1.6;">
                    Reflect on how university life is affecting you and compare your profile with
                    <strong>{n_respondents} surveyed university students</strong> in a calm, private workspace.
                </p>
            </div>
            <div style="flex-shrink:0;">{tree_svg}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- 2. Survey Logic & Cohort Reference ---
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
    "exam_sleep": "📚 Exams & Sleep",
    "study_difficulty": "🧠 Academic Workload & Focus",
    "financial": "🌱 Financial Well-Being",
    "social": "🤝 Campus & Social Connection",
}
AREA_NAMES = {k: v.split(" ", 1)[1] for k, v in AREA_TITLES.items()}

GROUP_COLORS = {
    "Lower": "#2D6A4F",
    "Moderate": "#D97706",
    "Higher": "#C84B31",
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
        height=300,
        bargap=0.36,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=10, r=10, t=10, b=35),
        legend=dict(orientation="h", y=-0.22, font=dict(color="#1B2A24")),
    )
    return fig


# --- 3. Render Interface ---
_, top_right = st.columns([4, 1])
with top_right:
    particles_on = st.toggle("🌸 Blossom Particles", value=True)

inject_botanical_ui(enable_particles=particles_on)
render_hero_banner(ref["n_respondents"])

st.markdown("**Explore a sample student profile or reset your responses:**")
b1, b2, b3, b4 = st.columns(4)
b1.button("🌿 Low Stress Sample", on_click=fill_example, args=("Lower",), use_container_width=True)
b2.button("🍂 Moderate Sample", on_click=fill_example, args=("Moderate",), use_container_width=True)
b3.button("🌺 Higher Stress Sample", on_click=fill_example, args=("Higher",), use_container_width=True)
b4.button("↺ Clear Responses", on_click=clear_answers, use_container_width=True)

answers = [st.session_state.get(k) for k in ITEM_KEYS]
answered = sum(a is not None for a in answers)
st.progress(answered / 15, text=f"{answered} of 15 Questions Answered")

left_col, right_col = st.columns([1.55, 1], gap="large")

with left_col:
    sections = [(AREA_TITLES[d], [int(q[1:]) for q in items]) for d, items in ref["dimensions"].items()]
    grouped = {n for _, nums in sections for n in nums}
    sections.append(("🍃 Emotional & Mood Regulation", [n for n in range(1, 16) if n not in grouped]))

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
                <div class="botanical-kicker">Live Summary Panel</div>
                <h3 style="margin-top:0.2rem; color:#1B4332;">Awaiting Completion</h3>
                <p style="color:#52665D; font-size:0.92rem; line-height:1.6;">
                    You have answered <strong>{answered} of 15</strong> statements. Complete the remaining
                    <strong>{15 - answered}</strong> items on the left—or click one of the sample profile
                    buttons above—to generate your personalized stress profile and dimension breakdown.
                </p>
                <div class="sage-callout" style="font-size:0.86rem;">
                    <strong>Privacy Note:</strong> Not a medical or psychological diagnosis. Your responses are
                    processed transiently in memory and are never stored or sent anywhere.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        result = score_answers([CHOICES.index(a) + 1 for a in answers], ref)
        badge_bg = GROUP_COLORS[result["group"]]

        st.markdown(
            f"""
            <div class="sage-card">
                <div class="botanical-kicker">Your Closest Cohort Match</div>
                <div style="display:inline-block; background:{badge_bg}; color:#FFFFFF;
                            padding:4px 12px; border-radius:999px; font-weight:600; font-size:0.85rem;
                            margin:0.35rem 0 0.6rem 0;">
                    {result['group']} Stress Group
                </div>
                <p style="color:#1B2A24; font-size:0.93rem; line-height:1.55;">
                    {GROUP_TEXT[result['group']]}
                </p>
                <p style="color:#52665D; font-size:0.82rem; margin-bottom:0;">
                    Matched alongside <strong>{ref['group_sizes'][result['group']]}</strong> of
                    <strong>{ref['n_respondents']}</strong> surveyed university peers.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sage-card"><div class="botanical-kicker">Dimension Breakdown</div>', unsafe_allow_html=True)
        st.plotly_chart(area_chart(result), use_container_width=True)
        ranked = sorted(result["dimensions"].items(), key=lambda kv: kv[1]["percentile"], reverse=True)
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
                <div class="botanical-kicker">Restorative Next Steps</div>
                <div class="sage-callout" style="font-size:0.88rem; line-height:1.55;">
                    • Connect with your campus guidance counselor or student wellness center.<br>
                    • Share how you are feeling with a trusted friend, family member, or mentor.<br>
                    • If you ever feel unsafe or overwhelmed, contact your local crisis support line right away.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        export_data = json.dumps(result, indent=2)
        st.download_button(
            label="📥 Export Summary Report (.JSON)",
            data=export_data,
            file_name="student_stress_summary.json",
            mime="application/json",
            use_container_width=True,
        )
