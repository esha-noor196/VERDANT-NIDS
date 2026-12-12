
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(
    page_title="VERDANT NIDS",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 VERDANT")
st.subheader("Network Intrusion Detection System")

# Connect to database
conn = sqlite3.connect("database/verdant.db")

df = pd.read_sql(
    "SELECT * FROM network_traffic",
    conn
)

conn.close()

# Dashboard metrics
total = len(df)
attacks = int((df["label"] == 1).sum())
normal = int((df["label"] == 0).sum())

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{total:,}")
col2.metric("Malicious Traffic", f"{attacks:,}")
col3.metric("Normal Traffic", f"{normal:,}")

st.divider()

# Attack distribution
st.header("Attack Analysis")

attack_data = df[df["label"] == 1]

fig = px.histogram(
    attack_data,
    x="attack_cat",
    color="attack_cat",
    title="Distribution of Attack Categories"
)

st.plotly_chart(fig, use_container_width=True)

# Protocol distribution
st.header("Network Protocol Analysis")

protocol_data = df["proto"].value_counts().reset_index()
protocol_data.columns = ["Protocol", "Count"]

fig2 = px.bar(
    protocol_data.head(10),
    x="Protocol",
    y="Count",
    title="Top 10 Network Protocols"
)

st.plotly_chart(fig2, use_container_width=True)

# Interactive filtering
st.header("Explore Network Traffic")

selected_label = st.selectbox(
    "Select Traffic Type",
    ["All", "Normal", "Attack"]
)

if selected_label == "Normal":
    filtered = df[df["label"] == 0]

elif selected_label == "Attack":
    filtered = df[df["label"] == 1]

else:
    filtered = df

st.dataframe(filtered.head(100), use_container_width=True)

st.caption("VERDANT | Network Traffic Analytics")