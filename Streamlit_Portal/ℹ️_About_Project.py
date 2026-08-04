"""Project background and delivery approach page."""
import streamlit as st
from utils.load_data import render_page_header
render_page_header("ABOUT THE PORTAL", "A practical model for public-service intelligence", "Government Fiscal Intelligence Portal provides a clear interface around representative service-performance analytics.")
left, right = st.columns([1.1, .9], gap="large")
with left:
    st.markdown("## Overview"); st.write("The portal centralises dashboard visualisations, dataset exploration and controlled artefact access. Its purpose is to show how operational records can be translated into clear, decision-ready service insights.")
    st.markdown("## Scope"); st.write("The current release covers historical reporting for eight digital services across eleven Delhi districts, with operational, satisfaction, complaint and adoption measures. It does not connect to live operational systems.")
with right: st.markdown("""<div class='feature-panel'><p>OBJECTIVES</p><h3>Measure what matters</h3><ul><li>Make demand and delivery performance visible</li><li>Compare districts and services consistently</li><li>Support evidence-based improvement discussions</li><li>Provide accessible data and artefact discovery</li></ul></div>""", unsafe_allow_html=True)
st.markdown("## Architecture"); st.markdown("""<div class='architecture'><div><b>Source layer</b><span>Excel and CSV source assets</span></div><i>→</i><div><b>Analytics layer</b><span>Power BI dashboard views</span></div><i>→</i><div><b>Experience layer</b><span>Streamlit intelligence portal</span></div></div>""", unsafe_allow_html=True)
st.markdown("## Technology stack"); st.markdown("<div class='stack-row'><span>Python</span><span>Streamlit</span><span>Pandas</span><span>OpenPyXL</span><span>Microsoft Power BI</span><span>Microsoft Excel</span></div>", unsafe_allow_html=True)
first, second = st.columns(2)
with first: st.markdown("### Delivery approach"); st.write("The solution follows a compact analytical workflow: structure source data, define measurable performance indicators, create focused visual views, and present the results through a resilient web interface.")
with second: st.markdown("### Future scope"); st.write("Future releases could introduce governed live data connections, scheduled refreshes, authentication, richer accessibility options, alerts for service thresholds and additional analytical views.")
