import streamlit as st
from pipeline.langgraph_pipeline import run_pipeline

st.title("AI Agent Pipeline")

query = st.text_input("Enter your query:")

if st.button("Run Pipeline"):

    result = run_pipeline(query)

    st.subheader("Final Output")

    st.text(result)