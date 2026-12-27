"""Home page — executive landing view of the portal."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.cards import (
    render_glance_tile,
    render_insight_card,
    render_kpi_card,
    render_tech_card,
)
from components.charts import make_monthly_trend_chart, make_performance_donut_chart
from components.footer import render_footer
from components.header import render_section_heading
from utils.calculations import SUPPLIED_KPIS, compute_dataset_kpis, compute_yoy_growth


def _go(page_name: str) -> None:
    st.session_state["page"] = page_name
    st.rerun()


def render_home(df: pd.DataFrame) -> None:
    """Render the Home landing page."""
    kpis = compute_dataset_kpis(df)
    yoy = compute_yoy_growth(df)

    # Hero Section (clean, no top pill badge)
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-title-row">
                <div class="hero-icon-badge">🏠</div>
                <h1 class="hero-title">Delhi e-Governance Citizen Service Performance Dashboard</h1>
            </div>
            <div class="hero-subtitle">Transforming Citizen Service Data into Actionable Operational Intelligence</div>
            <p class="hero-desc">
                An interactive Business Intelligence portal developed during my Business Analyst Internship,
                demonstrating how citizen service performance data can be analysed, monitored, and translated
                into meaningful operational insights using Microsoft Excel, Python, Pandas, Power BI, and Streamlit.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    btn_c1, btn_c2, btn_c3, _ = st.columns([1.35, 1.25, 1.45, 1.35])
    with btn_c1:
        if st.button("📊  Explore Dashboards", type="primary", width="stretch"):
            _go("Dashboard Overview")
    with btn_c2:
        if st.button("🗄️  Explore Dataset", type="secondary", width="stretch"):
            _go("Dataset Overview")
    with btn_c3:
        if st.button("📑  View Documentation", type="secondary", width="stretch"):
            _go("Documentation")

    # Project Introduction
    render_section_heading(
        "Project Introduction",
        "A centralized analytics portal connecting business requirements, structured data, and interactive reporting.",
        "🧭",
    )
    intro_l, intro_r = st.columns([1.35, 1])
    with intro_l:
        st.markdown(
            """
            <div class="info-card">
                <h4>🏛️ What This Project Is &amp; Why It Was Developed</h4>
                <p>
                    The <strong>Delhi e-Governance Analytics Portal</strong> consolidates citizen service
                    operational metrics—application volumes, pending backlogs, processing days, SLA compliance,
                    complaints, satisfaction, and digital adoption—into a single structured web application.
                </p>
                <p>
                    It was developed during a Business Analyst Internship to demonstrate how scattered
                    spreadsheets and manual reports can be organized into a reliable Business Intelligence
                    workflow, starting from BRD and FRD documentation and ending with interactive dashboards.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with intro_r:
        st.markdown(
            """
            <div class="info-card">
                <h4>✨ What You Can Explore Here</h4>
                <ul>
                    <li><strong>Three Power BI Dashboards</strong> with insights &amp; original <code>.pbix</code> download.</li>
                    <li><strong>Interactive Dataset Explorer</strong> with search, filters, data quality checks &amp; exports.</li>
                    <li><strong>BRD &amp; FRD Documentation</strong> summaries with original PDF downloads.</li>
                    <li><strong>Project Methodology</strong> covering the end-to-end BA &amp; BI lifecycle.</li>
                    <li><strong>SQL Data Exploration</strong> with five beginner-friendly SQLite queries.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # KPI Cards (9 Headline Metrics)
    render_section_heading(
        "Headline Service Performance KPIs",
        "Core project metrics from the dashboard overview (verified directly against the Excel 'Data' sheet).",
        "📈",
    )
    kpi_items = [
        ("Applications Received", f"{SUPPLIED_KPIS['applications_received']:,}", "📥", "Total submitted requests"),
        ("Applications Completed", f"{SUPPLIED_KPIS['applications_completed']:,}", "✅", f"{kpis['completion_rate']:.2f}% of received"),
        ("Pending Applications", f"{SUPPLIED_KPIS['pending_applications']:,}", "⏳", f"{kpis['pending_rate']:.2f}% open backlog"),
        ("Avg Processing Time", f"{SUPPLIED_KPIS['avg_processing_days']:.2f} Days", "⏱️", "Range: 2.5 – 12.0 days"),
        ("SLA Compliance", f"{SUPPLIED_KPIS['sla_compliance_pct']:.2f}%", "🎯", "Target band: ≥ 90%"),
        ("Citizen Satisfaction", f"{SUPPLIED_KPIS['citizen_satisfaction']:.2f} / 5", "⭐", "Scale: 1.0 – 5.0"),
        ("Complaints Received", f"{SUPPLIED_KPIS['complaints_received']:,}", "💬", f"{kpis['complaint_to_app_ratio']:.2f}% of applications"),
        ("Complaints Resolved", f"{SUPPLIED_KPIS['complaints_resolved']:,}", "🛠️", f"{kpis['complaint_resolution_rate']:.2f}% resolution rate"),
        ("Digital Adoption Rate", f"{SUPPLIED_KPIS['digital_adoption_pct']:.2f}%", "🌐", "Avg digital channel share"),
    ]
    for row_start in range(0, 9, 3):
        cols = st.columns(3)
        for idx, col in enumerate(cols):
            lbl, val, ico, meta = kpi_items[row_start + idx]
            with col:
                render_kpi_card(lbl, val, ico, meta)

    # Project at a Glance
    render_section_heading(
        "Project at a Glance",
        "Structural scope of the underlying Excel workbook (11 districts × 8 services × 24 monthly periods).",
        "🗂️",
    )
    g1, g2, g3, g4, g5, g6, g7 = st.columns(7)
    glance_data = [
        (g1, f"{kpis['records']:,}", "Dataset Records"),
        (g2, f"{kpis['columns']}", "Dataset Fields"),
        (g3, f"{kpis['districts']}", "Districts Covered"),
        (g4, f"{kpis['services']}", "Citizen Services"),
        (g5, f"{kpis['months_unique']}", "Calendar Months"),
        (g6, f"{kpis['quarters']}", "Reporting Quarters"),
        (g7, "2024–25", "Reporting Period"),
    ]
    for col, val, lbl in glance_data:
        with col:
            render_glance_tile(val, lbl)
    st.caption(
        "Coverage note: The Excel workbook spans **24 monthly periods (Jan 2024 – Dec 2025)** — "
        "12 calendar months and 4 quarters repeated across 2 calendar years (2,112 rows total)."
    )

    # Key Project Insights (Supplied vs App-Calculated)
    render_section_heading(
        "Key Project Insights",
        "Clearly distinguishing supplied headline metrics from rates calculated directly by this portal.",
        "💡",
    )
    ic1, ic2, ic3 = st.columns(3)
    with ic1:
        render_insight_card(
            "App-Calculated",
            "badge-calc",
            f"{kpis['completion_rate']:.2f}%",
            "Application Completion Rate",
            "Calculated as (840,657 ÷ 898,184) × 100. Shows over 93% of submitted citizen requests were completed.",
        )
    with ic2:
        render_insight_card(
            "App-Calculated",
            "badge-calc",
            f"{kpis['pending_rate']:.2f}%",
            "Pending Application Percentage",
            "Calculated as (57,527 ÷ 898,184) × 100. Represents the remaining share of applications still open.",
        )
    with ic3:
        render_insight_card(
            "App-Calculated",
            "badge-calc",
            f"{kpis['complaint_resolution_rate']:.2f}%",
            "Complaint Resolution Rate",
            "Calculated as (24,524 ÷ 27,984) × 100. Shows the proportion of registered citizen complaints closed.",
        )

    ic4, ic5, ic6 = st.columns(3)
    with ic4:
        render_insight_card(
            "Project Metric",
            "badge-supplied",
            f"{SUPPLIED_KPIS['sla_compliance_pct']:.2f}%",
            "SLA Compliance Rate",
            "Measures the average share of applications processed within service-level timelines (dataset mean: 91.56%).",
        )
    with ic5:
        render_insight_card(
            "Project Metric",
            "badge-supplied",
            f"{SUPPLIED_KPIS['citizen_satisfaction']:.2f} / 5",
            "Citizen Satisfaction Score",
            "Average feedback rating on a 1–5 scale (records fall in 3.8–4.8), rising alongside SLA performance.",
        )
    with ic6:
        yoy_note = (
            f" Volume grew {yoy['apps_yoy_pct']:.2f}% from 2024 ({yoy['apps_2024']:,}) to 2025 ({yoy['apps_2025']:,})."
            if yoy
            else ""
        )
        render_insight_card(
            "Project Metric",
            "badge-supplied",
            f"{SUPPLIED_KPIS['digital_adoption_pct']:.2f}%",
            "Digital Adoption Rate",
            f"Average share of citizens using digital channels across services.{yoy_note}",
        )

    # Interactive Data Snapshot
    render_section_heading(
        "Interactive Performance Snapshot",
        "Live Plotly charts generated directly from the Excel dataset (hover for exact values).",
        "📉",
    )
    ch1, ch2 = st.columns([1.35, 1])
    with ch1:
        st.plotly_chart(make_monthly_trend_chart(df), width="stretch")
    with ch2:
        st.plotly_chart(make_performance_donut_chart(df), width="stretch")

    # Technology Stack
    render_section_heading(
        "Technology Stack",
        "Tools used to prepare data, build dashboards, and deliver this interactive portal.",
        "🧰",
    )
    tech_items = [
        ("🐍 Python", "Core scripting language used for data inspection, processing, portal routing, and analytical calculations.", ""),
        ("🐼 Pandas", "Used for Excel ingestion, data quality auditing, KPI aggregations, and CSV exports.", ""),
        ("📗 Microsoft Excel", "Stores the original structured workbook (Data, Data Dictionary, Mapping, Read Me) with live validation formulas.", ""),
        ("📊 Power BI", "Original BI tool used to create the three interactive dashboard pages and downloadable .pbix report.", ""),
        ("🔄 Power Query", "Used for data shaping, standardization, and preparing clean tables inside the BI workflow.", ""),
        ("🧮 DAX", "Used for Power BI measures and dynamic KPI calculations across report slicers.", ""),
        ("🚀 Streamlit", "Frontend web framework powering this multi-page enterprise analytics portal and download hub.", ""),
        ("🗄️ SQLite", "Added as a supplementary enhancement during the portal rebuild for beginner-friendly SQL exploration.", "Supplementary"),
    ]
    for row_start in range(0, 8, 4):
        cols = st.columns(4)
        for idx, col in enumerate(cols):
            name, desc, badge = tech_items[row_start + idx]
            with col:
                render_tech_card(name, desc, badge)

    render_footer()
