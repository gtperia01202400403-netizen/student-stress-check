"""Student Stress Check: see how your answers compare with surveyed university students.
Not a diagnosis.

Run from the project root:  streamlit run app/app.py
"""
import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.scoring import load_reference, score_answers  # noqa: E402

st.set_page_config(page_title="Student Stress Check", page_icon="🎓", layout="centered")

CHOICES = ["Never", "Rarely", "Sometimes", "Often", "Always"]

# Wording follows the survey questionnaire (Mendeley Data, DOI 10.17632/428whwsk6c.2).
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
    "exam_sleep": "📚 Exams & sleep",
    "study_difficulty": "🧠 Studying",
    "financial": "💰 Money",
    "social": "🤝 Friends & campus life",
}
AREA_NAMES = {k: v.split(" ", 1)[1] for k, v in AREA_TITLES.items()}

GROUP_TEXT = {
    "Lower": "Your answers look like students who report **low stress in all four areas**.",
    "Moderate": (
        "Your answers look like students whose stress is **mostly about exams, sleep and "
        "studying**, with less coming from money or social life."
    ),
    "Higher": (
        "Your answers look like students who feel stress **across studying, money and "
        "social life**, not only exams."
    ),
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
    fig.add_bar(y=names, x=you, orientation="h", name="You", marker_color="#4c78a8",
                text=[f"{s:.1f}" for s in you], textposition="inside")
    fig.add_trace(go.Scatter(
        y=names, x=avg, mode="markers", name="Average student",
        marker=dict(symbol="line-ns", size=30, line=dict(width=4, color="#e45756")),
    ))
    fig.update_xaxes(range=[1, 5], tickvals=[1, 2, 3, 4, 5], ticktext=CHOICES)
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(height=330, bargap=0.35, margin=dict(l=10, r=10, t=10, b=10),
                      legend=dict(orientation="h", y=-0.18))
    return fig


st.title("🎓 Student Stress Check")
st.write(
    "How is student life affecting you? Tell us how often each statement applies to you, "
    f"and see how you compare with {ref['n_respondents']} university students who took "
    "part in a survey."
)
st.caption("Not a medical or psychological diagnosis. Your answers are not saved or sent anywhere.")

st.markdown("**Curious first?** See what a typical student in each group looks like:")
c1, c2, c3, c4 = st.columns(4)
c1.button("Lower", on_click=fill_example, args=("Lower",))
c2.button("Moderate", on_click=fill_example, args=("Moderate",))
c3.button("Higher", on_click=fill_example, args=("Higher",))
c4.button("Clear", on_click=clear_answers)

# Questions grouped by theme (areas come from the item grouping validated in notebook 02)
sections = [(AREA_TITLES[d], [int(q[1:]) for q in items]) for d, items in ref["dimensions"].items()]
grouped = {n for _, nums in sections for n in nums}
sections.append(("💭 Mood", [n for n in range(1, 16) if n not in grouped]))

st.divider()
for title, numbers in sections:
    st.subheader(title)
    for n in numbers:
        st.pills(f"{QUESTIONS[n - 1]}", CHOICES, selection_mode="single", key=f"q{n}")

answers = [st.session_state.get(k) for k in ITEM_KEYS]
answered = sum(a is not None for a in answers)
st.divider()
st.progress(answered / 15, text=f"{answered} of 15 answered")

if answered < 15:
    st.info("Answer all 15 statements to see your result, or tap an example above.")
else:
    result = score_answers([CHOICES.index(a) + 1 for a in answers], ref)

    with st.container(border=True):
        st.markdown("#### Your closest match")
        st.markdown(f"## {result['group']} stress group")
        st.markdown(GROUP_TEXT[result["group"]])
        st.caption(f"Among the {ref['n_respondents']} surveyed students, "
                   f"{ref['group_sizes'][result['group']]} were in this group.")

    st.markdown("#### Where you stand in each area")
    st.plotly_chart(area_chart(result))
    st.caption("Bars show your average answer in each area. The red line is the average "
               "surveyed student.")
    ranked = sorted(result["dimensions"].items(), key=lambda kv: kv[1]["percentile"], reverse=True)
    for dim, vals in ranked:
        p = vals["percentile"]
        share = p if p >= 50 else 100 - p
        direction = "higher" if p >= 50 else "lower"
        st.markdown(f"- **{AREA_NAMES[dim]}**: {level_words(p)} "
                    f"({direction} than about {share}% of surveyed students)")

    top_dim, top = ranked[0]
    if top["percentile"] >= 67:
        st.markdown(f"**Where you stand out most:** {AREA_NAMES[top_dim]}.")

    st.markdown("#### What you can do next")
    st.info(
        "- Talk with a guidance counselor or your campus support services. They can help "
        "whatever your result is.\n"
        "- Share how you feel with someone you trust, such as a friend, family member or teacher.\n"
        "- If you ever feel unsafe or think about harming yourself, contact your local "
        "emergency number or a crisis line right away."
    )

    with st.expander("How was this worked out?"):
        st.write(
            "Your 15 answers were compared with the average answers of three groups of "
            f"surveyed students (University of Anbar, Iraq, {ref['n_respondents']} students), "
            "and the closest group was chosen. Each area is the average of its related "
            "statements. The groups describe this survey sample only. They are not medical "
            "categories, and this tool cannot tell you whether you need support."
        )