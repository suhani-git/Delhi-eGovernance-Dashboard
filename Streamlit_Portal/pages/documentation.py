"""Documentation page — BRD & FRD summaries grounded strictly in the original PDFs."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.footer import render_footer
from components.header import render_page_header, render_section_heading
from utils.file_handler import format_file_size, get_asset_paths, read_file_bytes


def render_documentation() -> None:
    """Render the Documentation page for BRD, FRD, and centralized project downloads."""
    assets = get_asset_paths()
    brd_path = assets["brd"]
    frd_path = assets["frd"]

    render_page_header(
        "Business Analysis Artifacts",
        "Documentation",
        "Structured summaries and original downloads of the Business Requirements Document (BRD) and Functional Requirements Document (FRD).",
        icon="📑",
    )

    st.markdown(
        """
        <div class="info-banner">
            <strong>📋 Accuracy Note:</strong> Both summaries below are drawn directly from the original
            project PDF documents (<code>BRD.pdf</code> and <code>FRD_(1).pdf</code>).
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_brd, tab_frd, tab_hub = st.tabs([
        "📄 Business Requirements (BRD)",
        "⚙️ Functional Requirements (FRD)",
        "📦 All Project Downloads",
    ])

    # ── SECTION 1: BRD ────────────────────────────────────────────────
    with tab_brd:
        head_l, head_r = st.columns([2.0, 1.2])
        with head_l:
            st.markdown(
                """
                <div class="info-card">
                    <span class="insight-badge badge-supplied">BRD · Version 1.0 · Draft</span>
                    <h4>📄 Business Requirements Document — Delhi e-Governance Citizen Service Performance Dashboard</h4>
                    <p>
                        <strong>Prepared By:</strong> Suhani Gupta · Department of Information Technology, Delhi Secretariat (Summer Internship 2026)<br/>
                        <strong>Date:</strong> 1 July 2026 · <strong>Confidentiality:</strong> Internal use only · <strong>Length:</strong> 10 pages
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with head_r:
            st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
            brd_bytes = read_file_bytes(brd_path)
            if brd_bytes is not None and brd_path is not None:
                st.download_button(
                    f"⬇️  Download BRD (.pdf)",
                    data=brd_bytes,
                    file_name=brd_path.name,
                    mime="application/pdf",
                    width="stretch",
                )
            else:
                st.warning("Original `BRD.pdf` is missing from `assets/documents/`.")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Executive Summary &amp; Purpose</h4>
                    <p>
                        Defines the business objectives, project scope, stakeholders, and requirements for a
                        centralized analytical dashboard built using Microsoft Power BI with a Streamlit portal
                        for accessing the dashboard, dataset, and documents. Focuses on ten operational metrics:
                        Applications Received, Completed, Pending, Average Processing Time, SLA Compliance,
                        Citizen Satisfaction, Complaints Received, Complaints Resolved, Resolution Time, and Digital Adoption.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Business Problem &amp; Stakeholders</h4>
                    <p><strong>Stakeholder Context:</strong> Prepared by Suhani Gupta and submitted to the Department of Information Technology, Delhi Secretariat (Summer Internship 2026).</p>
                    <p style="margin-top:0.45rem;"><strong>Problem Statement:</strong> Reviewing performance separately across multiple reports makes it difficult to compare services and districts, spot pending backlogs, track processing efficiency and SLA compliance, monitor complaints/satisfaction, observe digital adoption trends, and identify improvement areas.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        c3, c4 = st.columns(2)
        with c3:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Project Objectives (10 listed in BRD)</h4>
                    <ul>
                        <li>Analyze performance of digital government services across Delhi districts.</li>
                        <li>Compare service performance using operational KPIs.</li>
                        <li>Monitor applications received, completed, and pending.</li>
                        <li>Evaluate service efficiency using processing time and SLA compliance.</li>
                        <li>Analyze citizen satisfaction and complaint resolution trends.</li>
                        <li>Study adoption of digital government services over time.</li>
                        <li>Identify operational bottlenecks using data analysis.</li>
                        <li>Present findings through interactive Excel and Power BI dashboards.</li>
                        <li>Demonstrate Business Analysis techniques in a government-related case study.</li>
                        <li>Provide recommendations based on analytical findings.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c4:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Project Scope (In Scope vs Out of Scope)</h4>
                    <p><strong style="color:#7DD3FC;">In Scope:</strong></p>
                    <ul>
                        <li>Interactive Power BI dashboard (three dashboard pages)</li>
                        <li>KPI cards, charts, and interactive filters</li>
                        <li>Streamlit portal with dashboard navigation &amp; dataset preview</li>
                        <li>Download access for BRD, FRD, dataset, and dashboard</li>
                    </ul>
                    <p style="margin-top:0.6rem;"><strong style="color:#FCD34D;">Out of Scope:</strong></p>
                    <ul>
                        <li>Live government database &amp; real-time data updates</li>
                        <li>User authentication / login</li>
                        <li>API integration &amp; automatic data refresh</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

        c5, c6 = st.columns(2)
        with c5:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Business Requirements (5 listed)</h4>
                    <ul>
                        <li>Present citizen service data clearly.</li>
                        <li>Enable users to monitor service performance easily.</li>
                        <li>Support district-wise and service-wise comparisons.</li>
                        <li>Provide portal access to the dashboard and project documents.</li>
                        <li>Help users make better decisions using visual reports.</li>
                    </ul>
                    <p style="margin-top:0.65rem;"><strong style="color:#7DD3FC;">Expected Outcomes (5 listed):</strong></p>
                    <ul>
                        <li>Better visualization of citizen service data.</li>
                        <li>Easier monitoring of service performance.</li>
                        <li>Faster analysis through interactive dashboards.</li>
                        <li>Improved understanding using charts and KPIs.</li>
                        <li>Centralized access to project files through the Streamlit portal.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c6:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Non-Functional Requirements, Assumptions &amp; Constraints</h4>
                    <p><strong>Non-Functional (7):</strong> Easy-to-use interface, fast dashboard loading, simple navigation, accurate visualization, browser compatibility, secure file storage, responsive Streamlit portal.</p>
                    <p style="margin-top:0.5rem;"><strong>Assumptions:</strong> Project dataset, manual updates, basic Power BI familiarity, internet access for portal usage.</p>
                    <p style="margin-top:0.5rem;"><strong>Constraints:</strong> No live database, no real-time updates, no user login/auth, internship timeline, scoped to available dataset.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── SECTION 2: FRD ────────────────────────────────────────────────
    with tab_frd:
        head_l, head_r = st.columns([2.0, 1.2])
        with head_l:
            st.markdown(
                """
                <div class="info-card">
                    <span class="insight-badge badge-calc">FRD · Functional Specification</span>
                    <h4>⚙️ Functional Requirements Document — Delhi e-Governance Citizen Service Performance Dashboard</h4>
                    <p>
                        <strong>Prepared By:</strong> Suhani Gupta, Business Analyst Intern · Department of Information Technology, Delhi Secretariat<br/>
                        <strong>Program:</strong> Summer Internship 2026 · <strong>Length:</strong> 3 pages
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with head_r:
            st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
            frd_bytes = read_file_bytes(frd_path)
            if frd_bytes is not None and frd_path is not None:
                st.download_button(
                    f"⬇️  Download FRD (.pdf)",
                    data=frd_bytes,
                    file_name=frd_path.name,
                    mime="application/pdf",
                    width="stretch",
                )
            else:
                st.warning("Original `FRD_(1).pdf` is missing from `assets/documents/`.")

        st.markdown("#### Functional Requirements Table (FR-01 to FR-07)")
        fr_rows = [
            {"FR ID": "FR-01", "Requirement": "Display overall KPI summary."},
            {"FR ID": "FR-02", "Requirement": "Display district-wise performance."},
            {"FR ID": "FR-03", "Requirement": "Display service-wise comparison."},
            {"FR ID": "FR-04", "Requirement": "Allow filtering by Year, District and Service."},
            {"FR ID": "FR-05", "Requirement": "Show performance insights and recommendations."},
            {"FR ID": "FR-06", "Requirement": "Allow users to navigate between dashboard pages."},
            {"FR ID": "FR-07", "Requirement": "Provide access to dashboard, dataset and project documents through the Streamlit portal."},
        ]
        st.dataframe(pd.DataFrame(fr_rows), width="stretch", hide_index=True)

        fc1, fc2 = st.columns(2)
        with fc1:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Dashboard Functionalities (3 Pages)</h4>
                    <ul>
                        <li><strong>Page 1 — Executive Overview:</strong> Displays key KPIs, charts, and summary information with Year, District, and Service filters.</li>
                        <li><strong>Page 2 — Operational Analysis:</strong> Compares districts and services using charts to identify trends and performance differences.</li>
                        <li><strong>Page 3 — Performance Insights:</strong> Presents overall performance insights alongside recommendations based on the analysis.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                """
                <div class="info-card">
                    <h4>Assumptions, Limitations &amp; Future Scope</h4>
                    <p><strong>Assumptions:</strong> Project dataset, manual updates, basic Power BI knowledge.</p>
                    <p style="margin-top:0.35rem;"><strong>Limitations:</strong> No real-time data connection, no user authentication, no automatic data refresh.</p>
                    <p style="margin-top:0.35rem;"><strong>Future Scope listed in FRD:</strong> Connect with SQL database (included in the SQL Data Exploration page), live data updates, user authentication, additional dashboard pages.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with fc2:
            st.markdown(
                """
                <div class="info-card">
                    <h4>Streamlit Portal Features (per FRD)</h4>
                    <ul>
                        <li>Home page</li>
                        <li>Dashboard overview</li>
                        <li>Dataset preview</li>
                        <li>Download BRD</li>
                        <li>Download FRD</li>
                        <li>Download Power BI dashboard</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                """
                <div class="info-card">
                    <h4>Technologies Listed in Original FRD</h4>
                    <ul>
                        <li><strong>Microsoft Power BI</strong> — Dashboard Development</li>
                        <li><strong>Python</strong> — Portal Development</li>
                        <li><strong>Streamlit</strong> — Web Portal</li>
                        <li><strong>Microsoft Excel</strong> — Dataset Management</li>
                    </ul>
                    <p style="margin-top:0.4rem; font-size:0.8rem;"><em>SQL/SQLite was listed under Future Scope in the original FRD and added as a supplementary enhancement in this portal.</em></p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown(
            """
            <div class="info-card">
                <h4>KPI &amp; Data Requirements Cross-Reference</h4>
                <p>
                    Exact field-level data definitions reside in the Excel workbook's <code>Data Dictionary</code> sheet
                    (viewable on the <strong>Dataset Overview</strong> page), and the 10 core operational KPIs are itemized
                    in the companion <code>BRD.pdf</code>.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── SECTION 3: CENTRALIZED DOWNLOAD HUB ──────────────────────────
    with tab_hub:
        render_section_heading(
            "Centralized Project Downloads",
            "Quick access to every verified original project file stored inside this portal.",
            "📥",
        )
        hub_items = [
            ("📊 Power BI Dashboard (.pbix)", assets["pbix"], "application/octet-stream", "Original 3-page Power BI report file."),
            ("📗 Original Excel Dataset (.xlsx)", assets["excel"], "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "Workbook containing Read Me, Data Dictionary, Mapping & Data sheets."),
            ("📄 Workbook Read Me CSV (.csv)", assets["readme_csv"], "text/csv", "Original uploaded CSV containing dataset notes/Read Me."),
            ("📑 Business Requirements Document (.pdf)", assets["brd"], "application/pdf", "Original 10-page BRD (v1.0, Draft)."),
            ("⚙️ Functional Requirements Document (.pdf)", assets["frd"], "application/pdf", "Original 3-page FRD specification."),
        ]
        for label, path, mime, desc in hub_items:
            col_info, col_btn = st.columns([2.5, 1.1])
            with col_info:
                st.markdown(
                    f"""
                    <div class="info-card" style="padding:0.9rem 1.15rem; margin-bottom:0.55rem;">
                        <h4 style="margin-bottom:0.2rem;">{label}</h4>
                        <p style="font-size:0.82rem;">{desc} · File: <code>{path.name if path else 'Missing'}</code> ({format_file_size(path)})</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with col_btn:
                st.markdown("<div style='height:0.55rem'></div>", unsafe_allow_html=True)
                raw = read_file_bytes(path)
                if raw is not None and path is not None:
                    st.download_button(
                        label="⬇️  Download",
                        data=raw,
                        file_name=path.name,
                        mime=mime,
                        key=f"hub_dl_{path.name}",
                        width="stretch",
                    )
                else:
                    st.warning("Missing")

    render_footer()
