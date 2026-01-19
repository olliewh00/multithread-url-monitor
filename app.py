import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Site Monitor", layout="wide")
st.title("🌐 Site Health Monitor")

# UPDATE THIS LINE TO MATCH YOUR FILENAME
df = pd.read_csv('results.csv', names=["time", "url", "status", "latency"], header=None)

# The rest of the code remains the same
df["time"] = pd.to_datetime(df["time"], format='%Y-%m-%d %H:%M:%S', errors='coerce')
df['ms'] = df['latency'].astype(str).str.extract('(\d+)').astype(float)
df = df.dropna(subset=["time"])

col1, col2 = st.columns([3, 1])
with col1:
    fig = px.line(df, x='time', y='ms', color='url', title="Response Time (ms)")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.write("### Recent Logs")
    st.table(df[['url', 'status', 'ms']].tail(10))