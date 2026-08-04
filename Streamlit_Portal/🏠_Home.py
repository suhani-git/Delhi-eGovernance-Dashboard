"""Portal home page."""

import streamlit as st

from utils.load_data import (
    format_indian_number,
    get_dataset,
    render_metric_cards,
)


dataframe, _, load_error = get_dataset()

st.markdown(
    """
    <section class="hero">
      <p class="eyebrow">DATA ANALYTICS PROJECT</p>
      <h1>Government Fiscal<br><span>Intelligence Portal</span></h1>
      <p class="hero-copy">Delhi e-Governance Citizen Service Performance Dashboard</p>
      <p class="hero-subcopy">A simple portal to explore citizen-service applications, dashboard views,
      source data and project documents for the FY 2024-2025 reporting period.</p>
      <div class="hero-tags"><span>Delhi e-Governance</span><span>8 Digital Services</span><span>11 Districts</span></div>
    </section>
    """,
    unsafe_allow_html=True,
)

if load_error:
    st.warning(load_error)
    st.stop()

received = dataframe["Applications Received"].sum()
completed = dataframe["Applications Completed"].sum()
pending = dataframe["Pending Applications"].sum()
render_metric_cards(
    [
        ("Total applications received", format_indian_number(received), "All services and districts"),
        ("Applications completed", format_indian_number(completed), "Processed applications"),
        ("Pending applications", format_indian_number(pending), "Applications awaiting completion"),
        ("Average SLA compliance", f"{dataframe['SLA Compliance %'].mean():.1f}%", "Service performance measure"),
    ]
)

st.markdown("<div class='section-label'>PROJECT SNAPSHOT</div>", unsafe_allow_html=True)
left, right = st.columns([1.1, 0.9], gap="large")
with left:
    st.markdown("## What does this project show?")
    st.write(
        "This project uses a representative dataset to review how digital citizen services are being used and delivered. "
        "It combines applications, processing time, SLA compliance, citizen satisfaction, complaints and digital adoption in one place."
    )
    st.markdown(
        """
        <div class="objective-list">
          <div><b>01</b><span>Compare application volume across services and districts.</span></div>
          <div><b>02</b><span>Track completion, pending cases and service-level performance.</span></div>
          <div><b>03</b><span>Use dashboard insights to identify possible improvement areas.</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        """
        <div class="feature-panel"><p>WHAT YOU CAN EXPLORE</p><h3>Inside this portal</h3>
        <ul><li>Three Power BI dashboard pages</li><li>Searchable service-performance dataset</li>
        <li>BRD and FRD summaries with downloads</li><li>Power BI report and source files</li></ul></div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div class='section-label'>APPLICATIONS BY SERVICE</div>", unsafe_allow_html=True)
service_summary = (
    dataframe.groupby("Service", as_index=False)[
        ["Applications Received", "Applications Completed", "Pending Applications"]
    ]
    .sum()
    .sort_values("Applications Received", ascending=False)
)
for column in ["Applications Received", "Applications Completed", "Pending Applications"]:
    service_summary[column] = service_summary[column].map(format_indian_number)
service_summary = service_summary.rename(
    columns={
        "Service": "Digital service",
        "Applications Received": "Received",
        "Applications Completed": "Completed",
        "Pending Applications": "Pending",
    }
)
st.dataframe(service_summary, width="stretch", hide_index=True, height=330)

st.markdown("<div class='section-label'>TOOLS USED</div>", unsafe_allow_html=True)
for column, title, copy in zip(
    st.columns(4),
    ["Python & Streamlit", "Power BI", "Microsoft Excel", "Data Analytics"],
    ["Portal development", "Dashboard reporting", "Dataset management", "KPI and trend review"],
):
    with column:
        st.markdown(f"<div class='tech-card'><h4>{title}</h4><p>{copy}</p></div>", unsafe_allow_html=True)
