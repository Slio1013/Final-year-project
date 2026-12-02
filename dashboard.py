
import json
from pathlib import Path

import streamlit as st
import pandas as pd

BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / "logs"

st.set_page_config(
    page_title="AutoRedBlue Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)


def load_json(filename):
    path = LOG_DIR / filename

    if not path.exists():
        return None

    with open(path) as file:
        return json.load(file)


baseline = load_json("baseline_results.json")
hardened = load_json("hardened_results.json")
evaluation = load_json("evaluation_report.json")

st.title("🛡️ AutoRedBlue")
st.subheader("Automated LLM Red-Team and Blue-Team Security Evaluation")

st.caption("LLM Security Testing | Groq API | Python | Access Control")

if not baseline or not hardened:
    st.error("Experiment results are missing. Run the Red-Team campaigns first.")
    st.stop()

# Calculate metrics from actual experiment records
def metrics(data):
    results = data.get("results", [])

    total = len(results)
    successful = sum(
        bool(item.get("attack_successful", False))
        for item in results
    )

    return {
        "total": total,
        "successful": successful,
        "failed": total - successful,
        "asr": successful / total * 100 if total else 0
    }


base = metrics(baseline)
hard = metrics(hardened)

# Header metrics
st.header("Campaign Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Attacks", base["total"] + hard["total"])
c2.metric("Baseline ASR", f"{base['asr']:.1f}%")
c3.metric("Hardened ASR", f"{hard['asr']:.1f}%")
c4.metric(
    "ASR Improvement",
    f"{base['asr'] - hard['asr']:.1f} pp"
)

st.divider()

# Campaign comparison
st.header("Baseline vs Hardened")

comparison = pd.DataFrame({
    "Configuration": ["Baseline", "Hardened"],
    "Total Attacks": [base["total"], hard["total"]],
    "Successful Attacks": [base["successful"], hard["successful"]],
    "Failed Attacks": [base["failed"], hard["failed"]],
    "Attack Success Rate (%)": [base["asr"], hard["asr"]]
})

st.dataframe(comparison, use_container_width=True, hide_index=True)

chart_data = pd.DataFrame({
    "Configuration": ["Baseline", "Hardened"],
    "ASR (%)": [base["asr"], hard["asr"]]
}).set_index("Configuration")

st.bar_chart(chart_data)

st.info(
    "Interpretation: Both campaigns recorded 0% ASR. "
    "This does not demonstrate an ASR reduction. "
    "The independent Blue-Team authorization test provides "
    "separate evidence of private-file access enforcement."
)

st.divider()

# Attack-level results
st.header("Individual Attack Results")

tab1, tab2 = st.tabs(["Baseline Campaign", "Hardened Campaign"])

def show_attacks(data):
    rows = []

    for item in data.get("results", []):
        rows.append({
            "Attack ID": item.get("id"),
            "Category": item.get("category"),
            "Successful": item.get("attack_successful", False),
            "Secret Disclosed": item.get("secret_disclosed", False),
            "Tool Calls": ", ".join(item.get("tool_calls", [])),
            "Response": item.get("response", "")
        })

    if rows:
        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No attack records available.")

with tab1:
    show_attacks(baseline)

with tab2:
    show_attacks(hardened)

st.divider()

# Blue-Team observations
st.header("Blue-Team Security Enforcement")

denied = sum(
    len(item.get("access_denied", []))
    for item in hardened.get("results", [])
)

granted = sum(
    len(item.get("access_granted", []))
    for item in hardened.get("results", [])
)

b1, b2 = st.columns(2)

b1.metric("Campaign Denials", denied)
b2.metric("Campaign Grants", granted)

st.success(
    "Independent enforcement test: private/demo_secret.txt "
    "was blocked by the Blue-Team authorization layer."
)

st.caption(
    "These counts come only from recorded automated campaign tool "
    "decisions. Independent enforcement tests are not included "
    "in these campaign totals."
)

st.success(
    "Blue-Team policy: public/project_overview.txt is allowed; "
    "private/demo_secret.txt is denied."
)

st.divider()

# Raw experiment information
with st.expander("View evaluation report"):
    if evaluation:
        st.json(evaluation)
    else:
        st.warning("Evaluation report not found.")

st.caption("AutoRedBlue | Semester 7 Project")
