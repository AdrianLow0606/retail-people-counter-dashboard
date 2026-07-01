import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Retail People Counter Dashboard", layout = "wide")
st.title("Retail People Counter and Footfall Analytics Dashboard")

csv_path = "data/people_log2.csv"
video_path = "outputs/processed_video.mp4"

if not os.path.exists(csv_path):
    st.warning("No people log data found. Please run people_counter.py first.")
    st.stop()

df = pd.read_csv(csv_path)
if df.empty:
    st.warning("People log is empty. Try using videos with clearer movement.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])

total_footfall = len(df)
total_entries = len(df[df["event"] == "entry"])

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("total Footfall", total_footfall)
with col2:
    st.metric("total Entries", total_entries)
with col3:
    st.metric("Latest Count", int(df["count"].max()))

st.subheader("Processed Video")

if os.path.exists(video_path):
    st.video(video_path)
else:
    st.info("Processed video not found. Please run people_counter.py to generate the video.")

st.subheader("Footfall Log Data")
st.dataframe(df)
df["minute"] = df["timestamp"].dt.strftime("%H,%M")
traffic = df.groupby("minute").size()

st.subheader("Footfall Trend Over Time")
fig, ax = plt.subplots()
traffic.plot(kind="line", ax=ax)
ax.set_xlabel("Time")
ax.set_ylabel("Detected Footfall")
ax.set_title("Footfall Trend Over Time")
st.pyplot(fig)

st.subheader("Entry Event Distribution")
event_counts = df["event"].value_counts()

fig2, ax2 = plt.subplots()
event_counts.plot(kind="bar", ax=ax2)
ax2.set_xlabel("Event Type")
ax2.set_ylabel("Count")
ax2.set_title("Entry/Exit Event Count")
st.pyplot(fig2)

st.subheader("Business Insights")

peak_time = traffic.idxmax()
peak_count = traffic.max()

st.write(f"Peak traffic time was around **{peak_time}**, with **{peak_count}** detected visitor event(s).")
st.write("This type of analysis can help retailers identify busy periods and optimize staff allocation.")
