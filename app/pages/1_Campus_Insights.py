"""Campus Insights: plain-language view of how stress differs between groups of students.
Built for guidance counselors and student affairs staff.
"""
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.insights import load_insights  # noqa: E402

st.set_page_config(page_title="Campus Insights", page_icon="📊", layout="centered")

AREA_NAMES = {
    "exam_sleep": "Exams & sleep",
    "study_difficulty": "Studying",
    "financial": "Money",
    "social": "Friends & campus life",
}
GROUP_COLORS = {"Lower": "#a6cee3", "Moderate": "#fdbf6f", "Higher": "#e45756"}
SCALE_LABELS = ["Never", "Rarely", "Sometimes", "Often", "Always"]


@st.cache_data
def get_insights() -> dict:
    return load_insights()


try:
    ins = get_insights()
except FileNotFoundError:
    st.error("The summary file is missing. Run `python src/insights.py` once, then reload this page.")
    st.stop()

overall = ins["overall"]
min_n = ins["min_n"]

st.title("📊 Campus Insights")
st.write(
    "See where student stress is concentrated and how it differs between groups of students. "
    f"All figures come from a survey of {ins['n_total']} university students (University of "
    "Anbar, Iraq)."
)
st.caption(
    "These are group averages from one university. They do not describe individual students, "
    "cannot show what causes stress, and should not be used to identify or judge anyone."
)

# ---- At a glance -----------------------------------------------------------------------
top_area = max(overall["area_means"], key=overall["area_means"].get)
low_area = min(overall["area_means"], key=overall["area_means"].get)
c1, c2, c3 = st.columns(3)
c1.metric("Students surveyed", ins["n_total"])
c2.metric("In the Higher stress group", f"{overall['group_shares']['Higher']:.0f}%")
c3.metric("Highest-scoring area", AREA_NAMES[top_area])
st.write(
    f"Across all students, **{AREA_NAMES[top_area]}** scored highest "
    f"({overall['area_means'][top_area]:.1f} out of 5) and **{AREA_NAMES[low_area]}** lowest "
    f"({overall['area_means'][low_area]:.1f} out of 5)."
)

# ---- Three stress groups ---------------------------------------------------------------
st.header("How students are spread across three stress groups")
fig = go.Figure()
for g in ("Lower", "Moderate", "Higher"):
    share = overall["group_shares"][g]
    fig.add_bar(y=["All students"], x=[share], name=g, orientation="h",
                marker_color=GROUP_COLORS[g], text=[f"{g} {share:.0f}%"], textposition="inside")
fig.update_layout(barmode="stack", height=130, margin=dict(l=10, r=10, t=10, b=10),
                  showlegend=False)
fig.update_xaxes(range=[0, 100], title="% of students")
st.plotly_chart(fig)

profile = pd.DataFrame(overall["group_profile"]).T.rename(columns=AREA_NAMES).round(1)
profile.index.name = "Stress group"
st.markdown(
    "- **Lower:** low stress in all four areas.\n"
    "- **Moderate:** stress mostly about exams, sleep and studying; much less about money or "
    "social life.\n"
    "- **Higher:** stress across studying, money and social life, not only exams."
)
with st.expander("See the average score of each group in each area (1 = Never, 5 = Always)"):
    st.table(profile)
    st.caption("The groups are convenient segments of a continuum, not sharply separated "
               "categories, and they are not medical categories.")

# ---- Compare two groups ----------------------------------------------------------------
st.header("Compare two groups")
labels = {k: v["label"] for k, v in ins["variables"].items()}
var = st.selectbox("Compare students by", list(labels), format_func=labels.get)
vinfo = ins["variables"][var]
cats = vinfo["categories"]

col_a, col_b = st.columns(2)
a = col_a.selectbox("Group A", cats, index=0, key=f"a_{var}")
b = col_b.selectbox("Group B", cats, index=1, key=f"b_{var}")

if a == b:
    st.info("Choose two different groups to compare.")
else:
    pair = vinfo["pairs"][f"{a}|{b}"]
    na, nb = vinfo["groups"][a]["n"], vinfo["groups"][b]["n"]
    areas = ins["areas"]

    fig = go.Figure()
    fig.add_bar(y=[AREA_NAMES[x] for x in areas], x=[vinfo["groups"][a]["means"][x] for x in areas],
                orientation="h", name=f"{a} ({na} students)", marker_color="#4c78a8")
    fig.add_bar(y=[AREA_NAMES[x] for x in areas], x=[vinfo["groups"][b]["means"][x] for x in areas],
                orientation="h", name=f"{b} ({nb} students)", marker_color="#f58518")
    fig.update_xaxes(range=[1, 5], tickvals=[1, 2, 3, 4, 5], ticktext=SCALE_LABELS)
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(barmode="group", height=330, margin=dict(l=10, r=10, t=10, b=10),
                      legend=dict(orientation="h", y=-0.18))
    st.plotly_chart(fig)

    if pair["small_n"]:
        st.warning(f"One of these groups has fewer than {min_n} students, so the comparison "
                   "would not be reliable. Averages are shown for reference only.")
    else:
        st.markdown("**What stands out**")
        ordered = sorted(areas, key=lambda x: abs(pair["areas"][x]["diff"]), reverse=True)
        for area in ordered:
            r = pair["areas"][area]
            ma, mb = vinfo["groups"][a]["means"][area], vinfo["groups"][b]["means"][area]
            if r["clear"]:
                higher, lower = (a, b) if r["diff"] > 0 else (b, a)
                hi, lo = max(ma, mb), min(ma, mb)
                st.markdown(f"- **{AREA_NAMES[area]}:** {higher} students scored higher than "
                            f"{lower} students ({hi:.1f} vs {lo:.1f} out of 5). "
                            "**This is a clear difference.**")
            else:
                st.markdown(f"- **{AREA_NAMES[area]}:** no clear difference "
                            f"({a} {ma:.1f}, {b} {mb:.1f}).")
        with st.expander("How do we decide whether a difference is clear?"):
            st.write(
                "We use a statistical test that asks whether the gap is bigger than chance "
                "alone would probably produce. A difference counts as clear only when the "
                "evidence is strong, using a stricter standard than usual because four areas "
                f"are compared at once. Groups with fewer than {min_n} students are not "
                "compared. A clear difference between groups does not mean that one thing "
                "causes the other."
            )

# ---- Who is in each stress group ------------------------------------------------------
st.header(f"Stress groups by {labels[var].lower()}")
fig = go.Figure()
names = [f"{c} ({vinfo['groups'][c]['n']})" for c in cats]
for g in ("Lower", "Moderate", "Higher"):
    shares = [vinfo["groups"][c]["shares"][g] for c in cats]
    fig.add_bar(y=names, x=shares, name=g, orientation="h", marker_color=GROUP_COLORS[g],
                text=[f"{s:.0f}%" for s in shares], textposition="inside")
fig.update_layout(barmode="stack", height=90 + 55 * len(cats), margin=dict(l=10, r=10, t=10, b=10),
                  legend=dict(orientation="h", y=-0.25))
fig.update_xaxes(range=[0, 100], title="% of students in the group")
fig.update_yaxes(autorange="reversed")
st.plotly_chart(fig)
st.caption("Numbers in brackets are the number of students. Percentages for small groups "
           "can change a lot with just a few students.")

# ---- Keep in mind ---------------------------------------------------------------------
st.header("Things to keep in mind")
st.markdown(
    "- The survey covers one university at one point in time, and answers are self-reported.\n"
    "- Differences between groups are patterns in this sample. They do not show cause, and they "
    "may not apply to other schools or countries.\n"
    "- Groups with few students (for example postgraduates) cannot be compared reliably.\n"
    "- This is not a diagnostic tool. Students who may need support should be referred to "
    "your guidance and counseling services."
)