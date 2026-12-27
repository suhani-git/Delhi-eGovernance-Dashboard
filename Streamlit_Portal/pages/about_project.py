"""About Project page — context, scope, 12-stage methodology timeline, value & limitations."""

from __future__ import annotations

import streamlit as st

from components.cards import render_glance_tile
from components.footer import render_footer
from components.header import render_page_header, render_section_heading

METHODOLOGY_STAGES: list[tuple[str, str, str, bool]] = [
    ("01", "Business Problem Identification", "Recognized how scattered operational reports slow down monitoring across districts and services.", False),
    ("02", "Requirement Gathering", "Defined key operational KPIs, comparison dimensions, filters, and expected stakeholder views.", False),
    ("03", "BRD Preparation", "Documented business background, problem statement, objectives, scope, BRs, NFRs, and outcomes (v1.0).", False),
    ("04", "FRD Preparation", "Translated business needs into FR-01 through FR-07, 3-page dashboard design, and portal features.", False),
    ("05", "Dataset Research & Preparation", "Structured a clean operational dataset across 11 Delhi districts, 8 digital services, and 24 months.", False),
    ("06", "Data Cleaning (Python & Pandas)", "Checked completeness, data types, duplicate rows, missing values, and business rule constraints.", False),
    ("07", "Data Transformation (Excel & Power Query)", "Added live formulas (Record_ID, Quarter, Service Category lookup, Pending, Performance Status).", False),
    ("08", "KPI Development", "Defined 10+ core metrics spanning demand, backlog, processing speed, SLA, satisfaction, complaints, and adoption.", False),
    ("09", "DAX Calculations", "Created dynamic Power BI measures responsive to Year, District, and Service slicers.", False),
    ("10", "Power BI Dashboard Development", "Built three interactive report pages: Executive Overview, Operational Analysis, and Performance Insights.", False),
    ("11", "Streamlit Portal Development", "Built this enterprise-styled analytics portal for interactive exploration and centralized downloads.", False),
    ("12", "Testing & Validation", "Verified dataset accuracy, SQL outputs, downloads, navigation, and clean runtime behavior locally.", False),
    ("S", "Supplementary Enhancement: SQLite & Basic SQL", "Added as a supplementary enhancement (beyond the original internship scope) with 5 beginner-friendly SQL exploration queries on a single table.", True),
]


def render_about_project() -> None:
    """Render the About Project page."""
    render_page_header(
        "Project Overview & Methodology",
        "About Project",
        "Background, business problem, scope, end-to-end BA/BI methodology, value proposition, limitations, and future roadmap.",
        icon="⚙️",
    )

    # A. Project Background & B. Business Problem
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """
            <div class="info-card">
                <h4>🏛️ A. Project Background</h4>
                <p>
                    Digital government portals deliver essential citizen services—such as certificates,
                    grievance redressal, RTI requests, property registration, and ration card management.
                    As transaction volumes grow, structured monitoring becomes vital to evaluate service
                    responsiveness, equity across districts, and digital channel uptake.
                </p>
                <p style="margin-top:0.5rem;">
                    This Business Analyst Internship project demonstrates how structured documentation
                    and Business Intelligence dashboards work together to turn operational service records
                    into clear, decision-ready insight.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="info-card">
                <h4>⚠️ B. Business Problem</h4>
                <p>When operational data is scattered across separate spreadsheets or manual reports, it is difficult to:</p>
                <ul>
                    <li>Monitor overall application performance consistently.</li>
                    <li>Identify services or districts with growing pending applications.</li>
                    <li>Compare performance across all 11 Delhi districts side by side.</li>
                    <li>Track SLA compliance rates and spot underperforming periods.</li>
                    <li>Analyse complaint volumes and citizen resolution effectiveness.</li>
                    <li>Monitor processing turnaround times and satisfaction together.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # C. Objectives & D. Scope
    render_section_heading("Project Objectives & Scope", "Structured boundaries of this internship BI project.", "🎯")
    oc1, oc2 = st.columns([1.25, 1])
    with oc1:
        st.markdown(
            """
            <div class="info-card">
                <h4>🎯 C. Project Objectives</h4>
                <ul>
                    <li>Consolidate citizen service metrics into one intuitive analytical platform.</li>
                    <li>Compare district-wise and service-wise operational performance using standardized KPIs.</li>
                    <li>Surface SLA tier distribution, resolution speed, complaints, and digital adoption trends.</li>
                    <li>Demonstrate end-to-end Business Analyst skills: BRD, FRD, data quality validation, Power BI, and Streamlit.</li>
                    <li>Deliver practical, data-grounded operational recommendations for review discussions.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with oc2:
        st.markdown(
            """
            <div class="info-card">
                <h4>📐 D. Project Scope</h4>
                <p>The analytical dataset covers <strong>2,112 monthly records</strong> across 19 fields:</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        sc1, sc2 = st.columns(2)
        with sc1:
            render_glance_tile("11", "Delhi Districts")
            render_glance_tile("12", "Calendar Months")
        with sc2:
            render_glance_tile("8", "Digital Services")
            render_glance_tile("4", "Quarters (Q1–Q4)")
        st.caption("Covers **24 monthly periods (Jan 2024 – Dec 2025)** across 2024 and 2025.")

    # E. Project Methodology Timeline
    render_section_heading(
        "Project Methodology Workflow",
        "Twelve core stages from problem framing to tested portal delivery, plus the supplementary SQLite enhancement.",
        "🧭",
    )
    left_col, right_col = st.columns(2)
    for idx, (num, title, desc, is_supp) in enumerate(METHODOLOGY_STAGES):
        target = left_col if idx < 7 else right_col
        badge_cls = "step-num step-num-supp" if is_supp else "step-num"
        with target:
            st.markdown(
                f"""
                <div class="timeline-step">
                    <div class="{badge_cls}">{num}</div>
                    <div>
                        <div class="step-title">{title}</div>
                        <p class="step-desc">{desc}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # F. Business Value, G. Limitations, H. Future Enhancements
    render_section_heading("Value, Limitations & Future Roadmap", "Balanced view of what this project delivers and how it can evolve.", "🚀")
    v1, v2, v3 = st.columns(3)
    with v1:
        st.markdown(
            """
            <div class="info-card">
                <h4>💡 F. Business Value</h4>
                <ul>
                    <li>Centralizes monitoring of citizen service delivery metrics.</li>
                    <li>Highlights performance gaps across services and districts.</li>
                    <li>Supports structured SLA and backlog reviews.</li>
                    <li>Tracks complaint resolution alongside citizen satisfaction.</li>
                    <li>Improves visibility into digital channel adoption trends.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with v2:
        st.markdown(
            """
            <div class="info-card">
                <h4>🔒 G. Limitations</h4>
                <ul>
                    <li>No live database connection.</li>
                    <li>No API integration with external portals.</li>
                    <li>No real-time or automated scheduled refresh.</li>
                    <li>No user authentication / role-based access control.</li>
                    <li>Scoped to the 2024–2025 reporting workbook.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with v3:
        st.markdown(
            """
            <div class="info-card">
                <h4>🚀 H. Future Enhancements</h4>
                <ul>
                    <li>Live relational database integration (beyond local SQLite).</li>
                    <li>REST API integration with operational service portals.</li>
                    <li>Automated ETL pipelines and scheduled data refresh.</li>
                    <li>Predictive analytics for demand forecasting and SLA risk alerts.</li>
                    <li>Additional department-level reporting modules.</li>
                    <li>Secure role-based access control (RBAC) and audit logging.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Author Profile Card
    render_section_heading("Author Profile", "", "👩‍💻")
    st.markdown(
        """
        <div class="info-card">
            <h4>Suhani Gupta</h4>
            <p style="color:#38BDF8; font-weight:600; margin-bottom:0.45rem;">Analyst Intern | B.Tech CSE (AI &amp; ML)</p>
            <p>
                Developed this Business Intelligence project during Summer Internship 2026 to showcase
                practical skills across requirement documentation (BRD &amp; FRD), Excel data preparation, Python/Pandas
                analysis, Power BI dashboarding, Streamlit portal design, and beginner-friendly SQLite exploration.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_footer()
