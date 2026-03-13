import streamlit as st
from search import search

st.title("AI Semantic Search Engine")

query = st.text_input("Ask Interview Question")

if st.button("Search"):

    results = search(query)

    for r in results:
        st.write(r["metadata"]["question"])