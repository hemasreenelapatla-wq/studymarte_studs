import streamlit as st

def display_header():
    st.title("StudyMate :books:")
    st.sidebar.title("Menu")

def upload_pdf_widget():
    return st.file_uploader("Upload PDF", type=["pdf"])
    