import pandas as pd
import streamlit as st

st.title("Student Performance Analysis")

df = pd.read_csv("Student.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Summary")
st.write(df.describe())

if st.button("Show Dataset"):
	st.dataframe(df)
min_AGE = st.slider("Select Minimum AGE", 0,24,39)
filtered_df = df[df["AGE"] >=min_AGE]
st.dataframe(filtered_df)

upload_file = st.file_uploader("Upload CSV file")

st.bar_chart(df[AGE].value_counts())

