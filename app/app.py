"""Student Stress Check: Cognitive Labs 4D Telemetry & Self-Assessment.
Not a diagnosis.

Run from the project root:  streamlit run app/app.py
"""
import json
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.scoring import load_reference, score_answers  # noqa: E402
from src.ui_theme import apply_cognitive_4d_theme, render_4d_state_radar  # noqa: E402

st.set_page_config(
    page_title="Student Stress Check // Cognitive Labs",
    page_icon="💠",
    layout="centered",
)
apply_cognitive_4d_theme()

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

AREA_META = {
    "exam_sleep": ("DIMENSION α // EXAMS & CIRCADIAN LATENCY", "Exams & sleep"),
    "study_difficulty": ("DIMENSION β // COGNITIVE LOAD & STUDYING", "Studying"),
    "financial": ("DIMENSION γ // FINANCIAL PRESSURE VECTOR", "Money"),
    "social": ("DIMENSION δ // SOCIAL & CAMPUS INTEGRATION", "Friends & campus life"),
}

CLUSTER_LABELS = {
    "Lower": "Cluster 1 // Resilient Baseline & Balanced Load",
    "Moderate": "Cluster 2 // High Academic & Circadian Activation",
    "Higher": "Cluster 3 // Compounded Multi-Axial Stress Elevation",
}

GROUP_TEXT = {
    "Lower": "State vector aligns with students exhibiting low stress activation across all four psychometric axes.",
    "Moderate": "State vector aligns with students whose load concentrates in exams, circadian sleep latency, and study demand.",
    "Higher": "State vector aligns with students experiencing compounded elevation across academic, financial, and social axes.",
}

MICRO_PROTOCOLS = {
    "Lower": "Maintain current sleep-onset anchors and structured study intervals. Periodic check-ins keep baseline resilience steady during peak exam weeks.",
    "Moderate": "Institute a 20-minute wind-down buffer 45 minutes prior to intended sleep onset, and partition problem sets into 90-minute focused blocks with explicit recovery breaks.",
    "Higher": "Prioritize immediate decompression: connect with campus guidance services, offload non-essential commitments this week, and share your current load with a trusted peer or mentor.",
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
    names = [AREA_META[d][1] for d in result["dimensions"]]
    you = [v["score"] for v in result["dimensions"].values()]
    avg = [v["cohort_mean"] for v in result["dimensions"].values()]

    fig = go.Figure()
    fig.add_bar(
        y=names,
        x=you,
        orientation="h",
        name="Your Vector",
        marker=dict(
            color="rgba(56, 189, 248, 0.78)",
            line=dict(color="#38BDF8", width=1.5),
        ),
        text=[f"{s:.2f}" for s in you],
        textposition="inside",
        textfont=dict(family="JetBrains Mono", color="#0B101B", size=12),
    )
    fig.add_trace(
        go.Scatter(
            y=names,
            x=avg,
            mode="markers",
            name="Cohort Mean",
            marker=dict(symbol="line-ns", size=28, line=dict(width=3.5, color="#F59E0B")),
        )
    )
    fig.update_xaxes(
        range=[1, 5],
        tickvals=[1, 2, 3, 4, 5],
        ticktext=CHOICES,
        gridcolor="rgba(148, 163, 184, 0.14)",
        tickfont=dict(family="JetBrains Mono", size=11, color="#94A3B8"),
    )
    fig.update_yaxes(
        autorange="reversed",
        tickfont=dict(family="Inter", size=12, color="#E2E8F0"),
    )
    fig.update_layout(
        height=300,
        bargap=0.38,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(11, 16, 27, 0.55)",
        margin=dict(l=10, r=15, t=15, b=35),
        legend=dict(
            orientation="h",
            y=-0.22,
            font=dict(family="JetBrains Mono", size=11, color="#CBD5E1"),
        ),
    )
    return fig


# --- Header Block matching Figma Cognitive Labs Telemetry ---
answers = [st.session_state.get(k) for k in ITEM_KEYS]
answered = sum(a is not None for a in answers)
pct_calibrated = int((answered / 15) * 100)

st.markdown(
    f"""
    <div class="lab-kicker">STUDENT STRESS CHECK // COGNITIVE LABS</div>
    <h1 style="margin-top:0; margin-bottom:0.35rem; font-size:2.1rem; font-weight:700;">
        Assessment <span class="live-badge">LIVE SYNC</span>
    </h1>
    <div style="font-family:'JetBrains Mono', monospace; font-size:0.75rem; color:#94A3B8; margin-bottom:0.75rem;">
        BATTERY v4.2 // N={ref['n_respondents']} COHORT &nbsp;•&nbsp;
        Session Progress: <span style="color:#38BDF8;">{answered} / 15 Metrics Calibrated ({pct_calibrated}%)</span>
    </div>
    """,
    unsafe_allow_html=True,
)
st.progress(answered / 15)

# --- Live 4D State Vector Preview / Diagnostic Telemetry ---
if answered == 15:
    numeric_answers = [CHOICES.index(a) + 1 for a in answers]
    result = score_answers(numeric_answers, ref)
    dims = result["dimensions"]

    # Map the 4 validated dimensions onto the 4D State Radar (0-100 scale)
    load_pct = ((dims["study_difficulty"]["score"] - 1) / 4) * 100
    exhaust_pct = ((dims["exam_sleep"]["score"] - 1) / 4) * 100
    # Recovery is inverse of financial/strain burden; Focus is inverse of social/distraction strain
    recovery_pct = max(5.0, 100 - ((dims["financial"]["score"] - 1) / 4) * 100)
    focus_pct = max(5.0, 100 - ((dims["social"]["score"] - 1) / 4) * 100)

    composite_index = ((sum(numeric_answers) / 15 - 1) / 4) * 100
    ranked = sorted(dims.items(), key=lambda kv: kv[1]["percentile"], reverse=True)
    top_dim, top_vals = ranked[0]

    st.markdown(
        '<div class="cog-card cog-card-cyan">'
        '<div class="lab-kicker">💠 4D TOPOLOGY // STATE VECTOR &nbsp;•&nbsp; '
        '<span style="color:#F59E0B;">ACTIVE CALIBRATION</span></div>',
        unsafe_allow_html=True,
    )
    st.plotly_chart(
        render_4d_state_radar(load_pct, exhaust_pct, recovery_pct, focus_pct),
        use_container_width=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    badge_color = "#F59E0B" if result["group"] != "Lower" else "#38BDF8"
    st.markdown(
        f"""
        <div class="cog-card cog-card-amber">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span class="lab-kicker" style="color:#94A3B8;">COMPOSITE STRESS INDEX</span>
                <span style="font-family:'JetBrains Mono', monospace; font-size:0.72rem;
                             padding:2px 8px; border-radius:4px; background:rgba(245,158,11,0.16);
                             color:{badge_color}; border:1px solid {badge_color};">
                    {result['group'].upper()} GROUP
                </span>
            </div>
            <div style="display:flex; align-items:baseline; gap:14px; margin-top:6px;">
                <span class="metric-val-amber">{composite_index:.1f}</span>
                <span style="font-family:'JetBrains Mono', monospace; color:#64748B;">/ 100.0</span>
                <span style="font-family:'JetBrains Mono', monospace; font-size:0.8rem; color:#CBD5E1;">
                    {top_vals['percentile']}th Peak Percentile (N={ref['n_respondents']})
                </span>
            </div>
        </div>

        <div class="cog-card">
            <div class="lab-kicker" style="color:#F59E0B;">▲ PRIMARY STRESS VECTOR</div>
            <div style="font-weight:600; font-size:1rem; color:#F8FAFC;">
                {AREA_META[top_dim][1]} ({top_vals['score']:.2f} / 5.00 — {level_words(top_vals['percentile'])})
            </div>
        </div>

        <div class="cog-card">
            <div class="lab-kicker">❖ CLUSTER ASSIGNMENT</div>
            <div style="font-weight:600; font-size:0.98rem; color:#F8FAFC; margin-bottom:4px;">
                {CLUSTER_LABELS[result['group']]}
            </div>
            <div style="font-size:0.86rem; color:#94A3B8;">
                {GROUP_TEXT[result['group']]} ({ref['group_sizes'][result['group']]} of {ref['n_respondents']} cohort peers).
            </div>
        </div>

        <div class="cog-card cog-card-cyan">
            <div class="lab-kicker">📋 EVIDENCE-BASED CLINICAL MICRO-PROTOCOL</div>
            <div style="font-size:0.88rem; color:#CBD5E1; line-height:1.5;">
                {MICRO_PROTOCOLS[result['group']]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("📊 View Dimension Breakdown & Cohort Comparison", expanded=True):
        st.plotly_chart(area_chart(result), use_container_width=True)
        for dim, vals in ranked:
            p = vals["percentile"]
            share = p if p >= 50 else 100 - p
            direction = "higher" if p >= 50 else "lower"
            st.markdown(
                f"- **{AREA_META[dim][1]}**: {level_words(p)} "
                f"(`{direction} than ~{share}% of surveyed students`)"
            )

    # Anonymized vector export matching Figma button
    export_payload = json.dumps(
        {
            "group": result["group"],
            "composite_index": round(composite_index, 2),
            "dimensions": result["dimensions"],
        },
        indent=2,
    )
    st.download_button(
        label="⬇ DOWNLOAD ANONYMIZED STATE VECTOR (.JSON)",
        data=export_payload,
        file_name="student_stress_4d_vector.json",
        mime="application/json",
        use_container_width=True,
    )
else:
    st.markdown(
        """
        <div class="cog-card">
            <div class="lab-kicker">⚡ QUICK CALIBRATION PRESETS</div>
            <div style="font-size:0.86rem; color:#94A3B8;">
                Load a typical student centroid vector to preview the 4D radar immediately, or calibrate all 15 items below.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

c1, c2, c3, c4 = st.columns(4)
c1.button("Lower", on_click=fill_example, args=("Lower",), use_container_width=True)
c2.button("Moderate", on_click=fill_example, args=("Moderate",), use_container_width=True)
c3.button("Higher", on_click=fill_example, args=("Higher",), use_container_width=True)
c4.button("Clear", on_click=clear_answers, use_container_width=True)

# --- Survey Battery ---
st.markdown(
    """
    <div style="display:flex; justify-content:space-between; align-items:center; margin-top:1.25rem; margin-bottom:0.5rem;">
        <h3 style="margin:0; font-size:1.25rem;">Survey Battery</h3>
        <span class="lab-kicker" style="margin:0;">LIKERT-5 MATRIX</span>
    </div>
    """,
    unsafe_allow_html=True,
)

sections = [
    (AREA_META[d][0], [int(q[1:]) for q in items])
    for d, items in ref["dimensions"].items()
]
grouped = {n for _, nums in sections for n in nums}
sections.append(("DIMENSION ε // AFFECTIVE & MOOD REGULATION", [n for n in range(1, 16) if n not in grouped]))

for kicker_title, numbers in sections:
    st.markdown(
        f'<div class="cog-card"><div class="lab-kicker">{kicker_title}</div>',
        unsafe_allow_html=True,
    )
    for n in numbers:
        st.markdown(
            f'<div style="font-size:0.92rem; color:#E2E8F0; margin-top:0.55rem; margin-bottom:0.2rem;">'
            f'<span style="font-family:\'JetBrains Mono\', monospace; color:#F59E0B;">ITEM {n:02d}:</span> '
            f'“{QUESTIONS[n - 1]}”</div>',
            unsafe_allow_html=True,
        )
        st.pills(
            label=f"Item {n}",
            options=CHOICES,
            selection_mode="single",
            key=f"q{n}",
            label_visibility="collapsed",
        )
    st.markdown("</div>", unsafe_allow_html=True)

# --- Footer Ethics & Support Card ---
st.markdown(
    """
    <div class="cog-card" style="margin-top:1rem;">
        <div class="lab-kicker">🛡️ PRIVACY & CLINICAL BOUNDARY NOTICE</div>
        <div style="font-size:0.82rem; color:#94A3B8; line-height:1.5;">
            Not a medical or psychological diagnosis. Your responses are computed transiently in memory and are never saved or transmitted to any server.
            If you feel overwhelmed or unsafe, reach out to your campus guidance counselor, someone you trust, or a local crisis line.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
