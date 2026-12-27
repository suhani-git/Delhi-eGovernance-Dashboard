"""SQL Data Exploration page — supplementary beginner-friendly SQLite lab (5 queries)."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from components.cards import render_glance_tile
from components.footer import render_footer
from components.header import render_page_header, render_section_heading
from utils.data_loader import dataframe_to_csv_bytes
from utils.database import (
    BEGINNER_QUERIES,
    ensure_database,
    get_database_metadata,
    read_queries_sql_file,
    run_sql_query,
)


def _make_query_chart(query_id: str, res: pd.DataFrame):
    """Build a crisp compact Plotly chart for each of the 5 beginner queries."""
    fig = None
    if query_id == "q1":
        plot_df = res.sort_values("total_applications_received", ascending=True)
        fig = px.bar(plot_df, x="total_applications_received", y="District", orientation="h", color_discrete_sequence=["#2563EB"])
        fig.update_layout(title="Total Applications by District", xaxis_title="Applications", yaxis_title="")
    elif query_id == "q2":
        plot_df = res.sort_values("total_applications_received", ascending=True)
        fig = px.bar(plot_df, x="total_applications_received", y="Service", orientation="h", color_discrete_sequence=["#38BDF8"])
        fig.update_layout(title="Total Applications by Service", xaxis_title="Applications", yaxis_title="")
    elif query_id == "q3":
        plot_df = res.sort_values("total_pending_applications", ascending=True)
        fig = px.bar(plot_df, x="total_pending_applications", y="Service", orientation="h", color_discrete_sequence=["#F59E0B"])
        fig.update_layout(title="Pending Applications by Service", xaxis_title="Pending", yaxis_title="")
    elif query_id == "q4":
        plot_df = res.sort_values("avg_processing_days", ascending=True)
        fig = px.bar(plot_df, x="avg_processing_days", y="Service", orientation="h", color_discrete_sequence=["#0EA5E9"])
        fig.update_layout(title="Average Processing Days by Service", xaxis_title="Avg Days", yaxis_title="")
    elif query_id == "q5":
        plot_df = res.copy()
        plot_df["Period"] = plot_df["Year"].astype(str) + "-" + plot_df["Month"].str[:3]
        fig = px.line(plot_df, x="Period", y="total_applications_received", markers=True, color_discrete_sequence=["#38BDF8"])
        fig.update_layout(title="Monthly Applications Received (2024–2025)", xaxis_title="", yaxis_title="Applications", xaxis_tickangle=-40)

    if fig is not None:
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0", family="Inter, sans-serif", size=11),
            height=300,
            margin=dict(l=12, r=12, t=38, b=16),
            xaxis=dict(gridcolor="rgba(41, 65, 94, 0.55)", tickfont=dict(color="#B7C7DA")),
            yaxis=dict(gridcolor="rgba(41, 65, 94, 0.55)", tickfont=dict(color="#B7C7DA")),
            hoverlabel=dict(bgcolor="#0A1D38", bordercolor="#38BDF8", font=dict(color="#FFFFFF")),
        )
    return fig


def render_sql_exploration(df: pd.DataFrame) -> None:
    """Render the supplementary beginner-friendly SQLite exploration page."""
    db_path = ensure_database(df)
    meta = get_database_metadata(db_path)

    render_page_header(
        "Supplementary Enhancement · Beginner SQL",
        "SQL Data Exploration",
        "Five simple, beginner-friendly SQLite queries run live against a single-table database built from the project Excel dataset.",
        icon="💻",
    )

    st.markdown(
        """
        <div class="info-banner">
            <strong>💡 Supplementary Rebuild Enhancement:</strong> SQL and SQLite were not part of the original
            internship deliverables (listed under Future Scope in the original FRD). This single-table SQLite module
            uses only beginner SQL concepts: <code>SELECT</code>, <code>WHERE</code>, <code>GROUP BY</code>,
            <code>ORDER BY</code>, <code>COUNT</code>, <code>SUM</code>, and <code>AVG</code> — with no joins.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Database Metadata Summary
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        render_glance_tile(meta["db_name"], "Database Name")
    with m2:
        render_glance_tile(meta["table_name"], "Table Name")
    with m3:
        render_glance_tile(f"{meta['row_count']:,}", "Total Records")
    with m4:
        render_glance_tile(f"{meta['column_count']}", "Table Columns")
    with m5:
        render_glance_tile(f"{meta['file_size_kb']} KB", "SQLite File Size")

    ex1, ex2 = st.columns([1.45, 1])
    with ex1:
        with st.expander("📋 View Table Schema (citizen_services)"):
            st.dataframe(pd.DataFrame(meta["columns"]), width="stretch", hide_index=True, height=300)
    with ex2:
        sql_script = read_queries_sql_file()
        if sql_script:
            st.download_button(
                "⬇️  Download All 5 Queries (queries.sql)",
                data=sql_script.encode("utf-8"),
                file_name="queries.sql",
                mime="text/sql",
                width="stretch",
            )

    # Quick Index of all 5 queries
    render_section_heading(
        "Five Beginner SQL Queries",
        "Inspect each SQL statement, read the plain-English explanation, view live SQLite output & chart, and export results as CSV.",
        "🗃️",
    )

    for q in BEGINNER_QUERIES:
        chips_html = "".join(f'<span class="chip">{c}</span>' for c in q["concepts"])
        st.markdown(
            f"""
            <div class="info-card" style="margin-top:0.85rem; margin-bottom:0.55rem;">
                <span class="insight-badge badge-supp">Query {q['number']} of 5 · SQLite</span>
                <h4>🔎 {q['number']}. {q['title']}</h4>
                <p><strong style="color:#E2E8F0;">Business Question:</strong> {q['business_question']}</p>
                <div style="margin-top:0.45rem;">{chips_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col_sql, col_exp = st.columns([1.35, 1])
        with col_sql:
            st.code(q["sql"], language="sql")
        with col_exp:
            st.markdown(
                f"""
                <div class="info-card" style="height:auto; min-height:142px;">
                    <h4 style="font-size:0.9rem;">📝 Simple Explanation</h4>
                    <p style="font-size:0.84rem;">{q['explanation']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        try:
            result_df = run_sql_query(q["sql"], str(db_path))
            out_col, chart_col = st.columns([1.15, 1])
            with out_col:
                st.dataframe(result_df, width="stretch", hide_index=True, height=295)
            with chart_col:
                fig = _make_query_chart(q["id"], result_df)
                if fig is not None:
                    st.plotly_chart(fig, width="stretch")

            interp_col, dl_col = st.columns([3.0, 1.0])
            with interp_col:
                st.markdown(
                    f"""
                    <div class="info-banner" style="margin:0.15rem 0 0.9rem 0;">
                        <strong>📊 Interpretation:</strong> {q['interpretation']}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with dl_col:
                st.markdown("<div style='height:0.35rem'></div>", unsafe_allow_html=True)
                st.download_button(
                    "⬇️  Export CSV",
                    data=dataframe_to_csv_bytes(result_df),
                    file_name=f"sql_{q['id']}_{q['title'].lower().replace(' ', '_')}.csv",
                    mime="text/csv",
                    key=f"dl_{q['id']}",
                    width="stretch",
                )
        except Exception as exc:
            st.error(f"Error executing Query {q['number']}: {exc}")

        st.markdown("<hr style='border:0; border-top:1px solid rgba(33,59,93,0.75); margin:0.65rem 0 1.25rem 0;'/>", unsafe_allow_html=True)

    render_footer()
