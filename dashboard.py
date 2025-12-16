import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title("🧠 Dwell Time Dashboard")

df = pd.read_csv("dwell_times.csv")

st.metric("Unique Visitors", df["person_id"].nunique())
st.metric("Avg Dwell (s)", round(df["dwell_seconds"].mean(), 2))

st.subheader("Average Dwell per Zone")
st.bar_chart(df.groupby("zone")["dwell_seconds"].mean())

st.subheader("Live Data")
st.dataframe(df.tail(20))
