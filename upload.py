# Lets the web app use either the sample file or one the visitor uploads.
import tempfile
import streamlit as st


def pick_file(label, sample_path):
    uploaded = st.sidebar.file_uploader(label, type=["txt", "csv"])
    if uploaded is None:
        st.sidebar.caption("Showing the sample data.")
        return sample_path
    text = uploaded.getvalue().decode("utf-8", errors="ignore")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(text)
    return f.name
