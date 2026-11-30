"""Student Stress Check: calm botanical self-assessment & cohort comparison.
Not a diagnosis.

Run from the project root:  streamlit run app/app.py
"""
import json
import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.scoring import load_reference, score_answers  # noqa: E402
from src.ui_theme import apply_botanical_theme, render_blooming_tree_hero  # noqa: E402

st.set_page_config(
    page_title="Student Stress Check",
    page_icon="🌿",
    layout="wide",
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


# Top utility bar with particle toggle
top_left, top_right = st.columns([4, 1])
with top_right:
    particles_on = st.toggle("🌸 Blossom Particles", value=True)

apply_botanical_theme(enable_particles=particles_on)
render_blooming_tree_hero(
    title="Student Stress Check",
    subtitle=(
        f"Reflect on how university life is affecting you and compare your profile with "
        f"<strong>{ref['n_respondents']} surveyed university students</strong> in a calm, private workspace."
    ),
)

# Sample profile & reset controls
st.markdown("**Explore a sample student profile or reset your responses:**")
b1, b2, b3, b4 = st.columns(4)
b1.button("🌿 Low Stress Sample", on_click=fill_example, args=("Lower",), use_container_width=True)
b2.button("🍂 Moderate Sample", on_click=fill_example, args=("Moderate",), use_container_width=True)
b3.button("🌺 Higher Stress Sample", on_click=fill_example, args=("Higher",), use_container_width=True)
b4.button("↺ Clear Responses", on_click=clear_answers, use_container_width=True)

answers = [st.session_state.get(k) for k in ITEM_KEYS]
answered = sum(a is not None for a in answers)
st.progress(answered / 15, text=f"{answered} of 15 Questions Answered")

# Two-column layout: Left = Questionnaire (62%), Right = Live Summary Panel (38%)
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
