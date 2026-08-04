"""Government Fiscal Intelligence Portal application entry point."""

import streamlit as st
from pathlib import Path

from utils.load_data import apply_portal_style, render_sidebar_brand

BASE_DIR = Path(__file__).resolve().parent
st.set_page_config(page_title="Government Fiscal Intelligence Portal", page_icon="🏛️", layout="wide", initial_sidebar_state="expanded")
apply_portal_style(BASE_DIR)
render_sidebar_brand()
navigation = st.navigation({"Portal": [
    st.Page("pages/🏠_Home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/📊 Dashboard Overview.py", title="Dashboard Overview", icon="📊"),
    st.Page("pages/📂 Dataset Preview.py", title="Dataset Preview", icon="📂"),
    st.Page("pages/📄_Project_Documents.py", title="Project Documents", icon="📄"),
    st.Page("pages/ℹ️_About_Project.py", title="About Project", icon="ℹ️"),
]})
navigation.run()
