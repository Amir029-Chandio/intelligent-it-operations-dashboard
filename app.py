import streamlit as st
import pandas as pd
import plotly.express as px

from auth import login
from utils.anomaly_detection import detect_anomalies
from utils.alert_engine import alert_severity

st.set_page_config(page_title="AIOps MonitorX PRO", layout="wide")

# LOGIN CHECK
if not login():
    st.warning("Please login to access dashboard")
    st.stop()

st.title("📡 AIOps MonitorX PRO Dashboard")

# Load Data
df = pd.read_csv("data/synthetic_it_infra.csv")

# AI Processing
df = detect_anomalies(df)
df["severity"] = df.apply(alert_severity, axis=1)

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric("CPU Avg", f"{df['cpu_usage'].mean():.1f}%")
col2.metric("Memory Avg", f"{df['memory_usage'].mean():.1f}%")
col3.metric("Anomalies", int(df["anomaly"].sum()))
col4.metric("Critical Alerts", len(df[df["severity"] == "CRITICAL"]))

# ALERT TABLE
st.subheader("🚨 Active Alerts")
st.dataframe(df[df["severity"].isin(["HIGH", "CRITICAL"])].tail(20))

# CPU GRAPH
fig1 = px.line(df, x="timestamp", y="cpu_usage", title="CPU Usage Trend")
st.plotly_chart(fig1, use_container_width=True)

# MEMORY GRAPH
fig2 = px.line(df, x="timestamp", y="memory_usage", title="Memory Usage Trend")
st.plotly_chart(fig2, use_container_width=True)

# ANOMALY VISUAL
fig3 = px.scatter(
    df,
    x="timestamp",
    y="cpu_usage",
    color=df["severity"],
    title="AI Severity-Based Anomaly Detection"
)
st.plotly_chart(fig3, use_container_width=True)

# NETWORK TOPOLOGY (SIMPLE SIMULATION)
st.subheader("🌐 Network Topology (Simulated)")
nodes = ["Router", "Switch", "Server-1", "Server-2", "Database"]
edges = [
    ("Router", "Switch"),
    ("Switch", "Server-1"),
    ("Switch", "Server-2"),
    ("Server-1", "Database"),
    ("Server-2", "Database")
]

st.write("Nodes:", nodes)
st.write("Connections:", edges)