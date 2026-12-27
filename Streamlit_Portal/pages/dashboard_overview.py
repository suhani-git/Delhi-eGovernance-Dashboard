"""Dashboard Overview page — static previews of the 3 Power BI report pages + PBIX download."""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from components.charts import (
    make_adoption_bar_chart,
    make_district_bar_chart,
    make_service_bar_chart,
)
from components.footer import render_footer
from components.header import render_page_header, render_section_heading
from utils.file_handler import format_file_size, get_asset_paths, read_file_bytes

DASHBOARDS: list[dict[str, Any]] = [
    {
        "key": "Executive Overview",
        "num": "Dashboard 1",
        "title": "Executive Overview Dashboard",
        "screenshot_key": "executive_screenshot",
        "short_desc": "High-level leadership snapshot of overall demand, satisfaction, digital adoption, resolution time, and SLA compliance.",
        "purpose": "Provide decision-makers with a single-page summary of service volume and core quality metrics with Year, District, and Service slicers.",
        "questions": [
            "What is the overall citizen application volume and average SLA compliance?",
            "Which services and districts generate the highest demand?",
            "How do monthly application totals move across the calendar year?",
        ],
        "kpis": [
            "Applications Received: 898K (exact: 898,184)",
            "Citizen Satisfaction: 4.25 / 5",
            "Digital Adoption: 75.09%",
            "Average Resolution Time: 4.95 Days (distinct from 5.94 Avg Processing Days)",
            "SLA Compliance: 91.56%",
        ],
        "charts": [
            "Horizontal bar chart: Applications by Service (8 services)",
            "Horizontal bar chart: Applications by District (11 districts)",
            "Donut chart: Share of top 5 services by application volume",
            "Line chart: Sum of Applications Received by Month (January–December)",
        ],
        "insights": [
            "Public Grievance Portal (190K; exact 189,623) and Birth & Death Certificate Portal (168K; exact 168,430) account for the largest application volumes.",
            "North-West (114K; exact 114,357), West (105K), and South-West (102K) lead district demand; Central (48K) and New Delhi (40K) are lowest.",
            "Monthly application totals rise steadily from January (~72.0K combined across 2024–25) to November–December (~76.8K).",
            "Overall SLA compliance averages 91.56% with citizen satisfaction at 4.25/5 across the dataset.",
        ],
        "interpretation": "Demand is heavily concentrated in grievance handling and certificate services across high-population outer districts, while steady upward monthly volume highlights the need for scalable service delivery.",
        "recommendations": [
            "Prioritize monitoring and staffing capacity in top-volume districts (North-West, West, South-West).",
            "Track Public Grievance Portal and Birth & Death Certificate Portal closely due to their large volume share.",
            "Use monthly volume trends to plan ahead for peak demand months in Q3–Q4.",
        ],
    },
    {
        "key": "Operational Analysis",
        "num": "Dashboard 2",
        "title": "Operational Analysis Dashboard",
        "screenshot_key": "operational_screenshot",
        "short_desc": "District- and service-level comparison of application load, digital channel uptake, and turnaround vs satisfaction.",
        "purpose": "Compare operational workload across all 11 districts and 8 services to spot digital adoption gaps and processing bottlenecks.",
        "questions": [
            "Which services have the highest and lowest digital adoption?",
            "How does application demand vary from district to district?",
            "Is there a visible relationship between complaint resolution time and citizen satisfaction?",
        ],
        "kpis": [
            "Focused on comparative operational visuals (no standalone KPI cards).",
            "Interactive slicers: Year, District, Service.",
        ],
        "charts": [
            "Bar chart: Applications by Service (gold)",
            "Bar chart: Digital Adoption by Service (maroon)",
            "Bar chart: Applications by District (navy)",
            "Scatter/bubble chart: Average Resolution Time vs Average Citizen Satisfaction (1–5)",
        ],
        "insights": [
            "Digital File Tracking leads digital adoption (87.28% avg in Excel), followed by Citizen Helpdesk Portal (81.49% avg).",
            "Online Property Registration has the lowest digital adoption (59.43% avg) and longest processing time (9.49 days avg).",
            "Clear negative correlation between turnaround and satisfaction: Resolution Time vs Satisfaction r = −0.65 (Processing Days vs Satisfaction r = −0.66).",
            "Note on Power BI screenshot: the maroon 'Digital Adoption by Service' bar sums % across 264 rows per service (e.g., 23.0K vs 15.7K); the interactive chart below displays average %.",
        ],
        "interpretation": "Services with slower resolution times tend to receive lower citizen satisfaction ratings, and lower-adoption services like Property Registration involve more complex workflows.",
        "recommendations": [
            "Target citizen awareness and UX simplification for lower-adoption services (Online Property Registration, Online Ration Card).",
            "Investigate workflow bottlenecks in high-resolution-time services to lift satisfaction scores.",
            "Use AVERAGE aggregation for percentage metrics when presenting executive summaries.",
        ],
    },
    {
        "key": "Performance Insights",
        "num": "Dashboard 3",
        "title": "Performance Insights Dashboard",
        "screenshot_key": "performance_screenshot",
        "short_desc": "SLA performance tier breakdown, satisfaction by tier, and concise analytical insights with actionable recommendations.",
        "purpose": "Translate SLA compliance classifications into clear performance tiers and summarize key takeaways for operational reviews.",
        "questions": [
            "What share of total applications falls into each SLA Performance Status tier?",
            "How does citizen satisfaction change across Excellent, Good, Average, and Needs Improvement tiers?",
            "What key actions follow from the overall analysis?",
        ],
        "kpis": [
            "Average Resolution Time: 4.95 Days",
            "Average Citizen Satisfaction (1–5): 4.25",
            "Average SLA Compliance %: 91.56%",
        ],
        "charts": [
            "Donut chart: Application Distribution by Performance Status (345K / 38.43%, 189K / 21.06%, 185K / 20.63%, 179K / 19.88%)",
            "Horizontal bar chart: Average Citizen Satisfaction by Performance Status (Excellent 4.5, Good 4.4, Average 4.3, Needs Improvement 4.1)",
            "Text panels: Key Insights and Recommendations",
        ],
        "insights": [
            "Overall SLA compliance remains above 91% (91.56% average), with 2025 averaging 94.88% vs 88.24% in 2024.",
            "38.43% of total applications (345,193 across 834 records) fall into the 'Needs Improvement' tier (<90% SLA), heavily concentrated in 2024.",
            "Citizen satisfaction steps upward consistently by SLA tier: Needs Improvement (4.06) → Average (4.26) → Good (4.37) → Excellent (4.52).",
            "Public Grievance Portal carries the highest volume, while Digital File Tracking records the strongest digital adoption.",
        ],
        "interpretation": "Meeting SLA thresholds visibly correlates with higher citizen satisfaction scores. Tracking tier distribution over time highlights strong operational improvement from 2024 to 2025.",
        "recommendations": [
            "Improve processing speed for services with longer resolution times (Online Property Registration, RTI Online).",
            "Increase digital awareness and onboarding support for low-adoption services.",
            "Allocate additional staff or workload balancing to high-demand districts such as North-West and West.",
            "Conduct monthly reviews for records falling in the 'Needs Improvement' SLA tier (<90%).",
            "Sustain and build upon SLA compliance above 90%.",
        ],
    },
]


def _render_dashboard_detail(dash: dict[str, Any], assets: dict[str, Any]) -> None:
    img_path = assets.get(dash["screenshot_key"])

    st.markdown(
        f"""
        <div class="info-banner">
            <strong>{dash['num']} — {dash['title']}</strong> (Static Power BI Report Preview)<br/>
            <strong>Objective:</strong> {dash['purpose']}
        </div>
        """,
        unsafe_allow_html=True,
    )

    if img_path is not None and img_path.exists():
        st.markdown('<div class="screenshot-frame">', unsafe_allow_html=True)
        st.image(str(img_path), caption=f"{dash['title']} — Screenshot from original Power BI (.pbix) report", width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)
        with st.expander("🔍 Open Full-Resolution Screenshot View"):
            st.image(str(img_path), width="stretch")
    else:
        st.warning(
            f"Dashboard screenshot not found for **{dash['title']}**. "
            "Please add the original PNG file to `assets/dashboards/`."
        )

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        kpi_html = "".join(f"<li>{k}</li>" for k in dash["kpis"])
        st.markdown(
            f"""
            <div class="info-card">
                <h4>📌 KPIs Included</h4>
                <ul>{kpi_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        chart_html = "".join(f"<li>{c}</li>" for c in dash["charts"])
        st.markdown(
            f"""
            <div class="info-card">
                <h4>📊 Charts &amp; Visuals Included</h4>
                <ul>{chart_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c3, c4 = st.columns(2)
    with c3:
        obs_html = "".join(f"<li>{i}</li>" for i in dash["insights"])
        st.markdown(
            f"""
            <div class="info-card">
                <h4>🔎 Key Observations</h4>
                <ul>{obs_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        rec_html = "".join(f"<li>{r}</li>" for r in dash["recommendations"])
        st.markdown(
            f"""
            <div class="info-card">
                <h4>🎯 Interpretation &amp; Operational Recommendations</h4>
                <p><strong>Business Interpretation:</strong> {dash['interpretation']}</p>
                <ul style="margin-top:0.5rem;">{rec_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_dashboard_overview(df: pd.DataFrame) -> None:
    """Render the Dashboard Overview gallery, detail selector, and PBIX download."""
    assets = get_asset_paths()

    render_page_header(
        "Power BI Showcase",
        "Dashboard Overview",
        "Explore static previews of all three original Power BI dashboard pages, detailed analytical notes, and the downloadable .pbix report file.",
        icon="📊",
    )

    st.markdown(
        """
        <div class="info-banner">
            <strong>📌 Static Preview Notice:</strong> The screenshots below are exported from the original Microsoft Power BI report
            (<code>Delhi_eGovernance_Dashboard.pbix</code>). Download the <code>.pbix</code> file below to interact with live slicers and DAX measures in Power BI Desktop.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Prominent PBIX Download Card
    pbix_path = assets["pbix"]
    pbix_bytes = read_file_bytes(pbix_path)
    dl_col1, dl_col2 = st.columns([2.0, 1.25])
    with dl_col1:
        pbix_name = pbix_path.name if pbix_path else "Delhi_eGovernance_Dashboard.pbix"
        pbix_size = format_file_size(pbix_path)
        st.markdown(
            f"""
            <div class="info-card" style="margin-bottom:0.4rem;">
                <h4>📦 Complete Power BI Workbook ({pbix_name})</h4>
                <p>Contains all three report pages (Executive Overview, Operational Analysis, Performance Insights), data model, and slicers. File size: <strong>{pbix_size}</strong>.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with dl_col2:
        st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
        if pbix_bytes is not None and pbix_path is not None:
            st.download_button(
                label="⬇️  Download Power BI (.pbix)",
                data=pbix_bytes,
                file_name=pbix_path.name,
                mime="application/octet-stream",
                width="stretch",
            )
        else:
            st.warning("Original `.pbix` file is missing from `assets/dashboards/`.")

    # Three Dashboard Preview Cards
    render_section_heading(
        "Three Original Power BI Report Pages",
        "Select any dashboard card below to jump directly into its detailed breakdown.",
        "🖼️",
    )
    if "selected_dashboard" not in st.session_state:
        st.session_state["selected_dashboard"] = "Executive Overview"

    card_cols = st.columns(3)
    for idx, dash in enumerate(DASHBOARDS):
        with card_cols[idx]:
            img_path = assets.get(dash["screenshot_key"])
            if img_path is not None and img_path.exists():
                st.markdown('<div class="screenshot-frame" style="margin-bottom:0.6rem;">', unsafe_allow_html=True)
                st.image(str(img_path), width="stretch")
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.warning(f"Screenshot missing for {dash['title']}.")

            q_html = "".join(f"<li>{q}</li>" for q in dash["questions"])
            st.markdown(
                f"""
                <div class="info-card" style="min-height:245px;">
                    <span class="insight-badge badge-supplied">{dash['num']}</span>
                    <h4>{dash['title']}</h4>
                    <p>{dash['short_desc']}</p>
                    <p style="margin-top:0.45rem; color:#E2E8F0; font-size:0.82rem;"><strong>Answers:</strong></p>
                    <ul style="font-size:0.8rem;">{q_html}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                f"🔍  Explore {dash['key']}",
                key=f"btn_explore_{dash['key']}",
                type="primary" if st.session_state["selected_dashboard"] == dash["key"] else "secondary",
                width="stretch",
            ):
                st.session_state["selected_dashboard"] = dash["key"]
                st.rerun()

    # Dedicated Dashboard Detail View with clean switcher
    render_section_heading(
        "Detailed Dashboard Explorer",
        "Switch between all three Power BI report views to inspect full screenshots, KPIs, observations, and recommendations.",
        "📑",
    )
    options = [d["key"] for d in DASHBOARDS]
    selected = st.radio(
        "Select Dashboard View",
        options=options,
        index=options.index(st.session_state["selected_dashboard"]),
        horizontal=True,
        label_visibility="collapsed",
    )
    st.session_state["selected_dashboard"] = selected

    active_dash = next(d for d in DASHBOARDS if d["key"] == selected)
    _render_dashboard_detail(active_dash, assets)

    # Interactive Companion Charts
    render_section_heading(
        "Interactive Companion Charts (Python + Plotly)",
        "Live interactive equivalents built directly from the Excel 'Data' sheet so you can hover and compare exact values.",
        "📈",
    )
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(make_service_bar_chart(df), width="stretch")
    with c2:
        st.plotly_chart(make_district_bar_chart(df), width="stretch")

    st.plotly_chart(make_adoption_bar_chart(df), width="stretch")

    render_footer()
