
import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="Outage Triage MVP", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("outage_tickets_mock.csv")

def simple_rule_based_cause(text: str) -> str:
    t = text.lower()
    if any(w in t for w in ["branch", "tree", "limb", "vegetation"]):
        return "Tree Contact"
    if any(w in t for w in ["storm", "wind", "rain", "gust", "weather"]):
        return "Weather"
    if any(w in t for w in ["vehicle", "car", "truck", "collision", "pole hit"]):
        return "Vehicle"
    if any(w in t for w in ["squirrel", "bird", "animal"]):
        return "Animal"
    if any(w in t for w in ["planned", "maintenance", "work order", "wo-"]):
        return "Planned"
    if any(w in t for w in ["transformer", "fault", "leak", "thermal", "bushing", "fuse"]):
        return "Equipment Failure"
    return "Unknown"

st.title("⚡ Outage Ticket Triage - MVP Demo")

df = load_data()
st.write("Sample records:", df.shape[0])

# Sidebar filters
div = st.sidebar.selectbox("Division", ["(All)"] + sorted(df["division"].dropna().unique().tolist()))
cause = st.sidebar.selectbox("Known Cause (label)", ["(All)"] + sorted(df["known_cause"].dropna().unique().tolist()))

fdf = df.copy()
if div != "(All)":
    fdf = fdf[fdf["division"] == div]
if cause != "(All)":
    fdf = fdf[fdf["known_cause"] == cause]

# Inference preview
st.subheader("Inference Preview (Rule-based placeholder)")
fdf["predicted_cause"] = fdf["description"].fillna("").apply(simple_rule_based_cause)

# Basic metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Tickets", len(fdf))
with col2:
    acc = (fdf["predicted_cause"] == fdf["known_cause"]).mean() if len(fdf) else 0
    st.metric("Rule-based Accuracy", f"{acc*100:.1f}%")
with col3:
    st.metric("Customers Affected (sum)", int(fdf["customer_count"].sum()))

st.dataframe(fdf[["ticket_id","timestamp","division","customer_count","device_type","known_cause","predicted_cause","description"]].head(50))

st.caption("Note: This demo uses a naive rule-based classifier. Replace with an LLM or fine-tuned model for production.")
