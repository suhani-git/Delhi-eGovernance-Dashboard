"""Dataset Overview page — preview, search, filters, data quality, dictionary, downloads."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.cards import render_glance_tile
from components.footer import render_footer
from components.header import render_page_header, render_section_heading
from utils.calculations import (
    KPI_DEFINITIONS,
    compute_data_quality_report,
    compute_dataset_kpis,
)
from utils.data_loader import (
    dataframe_to_csv_bytes,
    load_data_dictionary,
    load_readme_notes,
    load_service_mapping,
)
from utils.file_handler import format_file_size, get_asset_paths, read_file_bytes


def render_dataset_overview(df: pd.DataFrame) -> None:
    """Render the interactive Dataset Overview page."""
    assets = get_asset_paths()
    excel_path = assets["excel"]
    kpis = compute_dataset_kpis(df)
    quality = compute_data_quality_report(df)

    render_page_header(
        "Data Explorer",
        "Dataset Overview",
        "Explore the project Excel dataset used to analyse citizen service delivery and operational performance.",
        icon="🗄️",
    )

    # Metadata summary tiles
    m1, m2, m3, m4, m5, m6 = st.columns(6)
    with m1:
        render_glance_tile(f"{kpis['records']:,}", "Records")
    with m2:
        render_glance_tile(f"{kpis['columns']}", "Columns")
    with m3:
        render_glance_tile(f"{kpis['districts']}", "Districts")
    with m4:
        render_glance_tile(f"{kpis['services']}", "Services")
    with m5:
        render_glance_tile("Jan '24 – Dec '25", "Reporting Period")
    with m6:
        render_glance_tile(f"{quality['completeness_pct']:.1f}%", "Completeness")

    st.markdown(
        f"""
        <div class="info-banner">
            <strong>📗 Source File:</strong> <code>{excel_path.name if excel_path else 'Missing'}</code> (Sheet: <code>Data</code>, {format_file_size(excel_path)}) ·
            2,112 monthly records across 11 Delhi districts and 8 digital government services.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Dataset Download Controls
    d1, d2, _ = st.columns([1.45, 1.35, 1.6])
    excel_bytes = read_file_bytes(excel_path)
    with d1:
        if excel_bytes is not None and excel_path is not None:
            st.download_button(
                "⬇️  Download Excel Dataset (.xlsx)",
                data=excel_bytes,
                file_name=excel_path.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch",
            )
        else:
            st.warning("Original `.xlsx` dataset not found in `assets/data/`.")
    with d2:
        csv_bytes = dataframe_to_csv_bytes(df)
        st.download_button(
            "⬇️  Download Dataset (.csv)",
            data=csv_bytes,
            file_name="delhi_egov_dataset_full.csv",
            mime="text/csv",
            width="stretch",
        )

    tab_preview, tab_quality, tab_dict, tab_notes = st.tabs([
        "🔎 Data Preview & Filters",
        "✅ Data Quality Report",
        "📘 Column Dictionary & Mapping",
        "📐 KPI Definitions & Read Me",
    ])

    # Tab 1: Interactive Data Preview
    with tab_preview:
        f1, f2, f3, f4 = st.columns([1, 1.2, 1.3, 1.1])
        with f1:
            years = ["All"] + [str(y) for y in sorted(df["Year"].unique().tolist())]
            sel_year = st.selectbox("Year", years, key="ds_year")
        with f2:
            districts = ["All"] + sorted(df["District"].unique().tolist())
            sel_district = st.selectbox("District", districts, key="ds_district")
        with f3:
            services = ["All"] + sorted(df["Service"].unique().tolist())
            sel_service = st.selectbox("Service", services, key="ds_service")
        with f4:
            statuses = ["All"] + sorted(df["Performance Status"].unique().tolist())
            sel_status = st.selectbox("Performance Status", statuses, key="ds_status")

        s1, s2, s3 = st.columns([1.8, 2.0, 0.9])
        with s1:
            search_text = st.text_input(
                "Search records (Record ID, District, Service, Month, Status...)",
                placeholder="e.g., North-West, Grievance, DG000010",
                key="ds_search",
            )
        with s2:
            all_cols = df.columns.tolist()
            sel_cols = st.multiselect(
                "Select Columns to Display",
                options=all_cols,
                default=all_cols,
                key="ds_cols",
            )
        with s3:
            row_limit = st.selectbox(
                "Rows to Show",
                options=[10, 20, 50, 100, 500, len(df)],
                index=1,
                format_func=lambda n: f"All ({n:,})" if n == len(df) else f"{n}",
                key="ds_rows",
            )

        filtered = df.copy()
        if sel_year != "All":
            filtered = filtered[filtered["Year"] == int(sel_year)]
        if sel_district != "All":
            filtered = filtered[filtered["District"] == sel_district]
        if sel_service != "All":
            filtered = filtered[filtered["Service"] == sel_service]
        if sel_status != "All":
            filtered = filtered[filtered["Performance Status"] == sel_status]
        if search_text.strip():
            mask = filtered.astype(str).apply(
                lambda col: col.str.contains(search_text.strip(), case=False, na=False)
            ).any(axis=1)
            filtered = filtered[mask]

        display_cols = sel_cols if sel_cols else all_cols
        display_df = filtered[display_cols].head(row_limit).copy()
        if "Date" in display_df.columns:
            display_df["Date"] = pd.to_datetime(display_df["Date"]).dt.strftime("%Y-%m-%d")

        st.caption(
            f"Showing **{len(display_df):,}** of **{len(filtered):,}** matching rows "
            f"(out of **{len(df):,}** total records)."
        )

        col_cfg = {}
        for col_name in display_df.columns:
            if col_name in {"Applications Received", "Applications Completed", "Pending Applications", "Complaints Received", "Complaints Resolved"}:
                col_cfg[col_name] = st.column_config.NumberColumn(format="%d")
            elif col_name in {"SLA Compliance %", "Digital Adoption %"}:
                col_cfg[col_name] = st.column_config.NumberColumn(format="%.1f%%")
            elif col_name in {"Average Processing Days", "Resolution Time", "Citizen Satisfaction (1-5)"}:
                col_cfg[col_name] = st.column_config.NumberColumn(format="%.1f")

        st.dataframe(display_df, width="stretch", height=420, hide_index=True, column_config=col_cfg)

        if len(filtered) != len(df) and len(filtered) > 0:
            st.download_button(
                f"⬇️  Download Filtered View ({len(filtered):,} rows) as CSV",
                data=dataframe_to_csv_bytes(filtered[display_cols]),
                file_name="delhi_egov_filtered.csv",
                mime="text/csv",
            )

    # Tab 2: Data Quality Report
    with tab_quality:
        render_section_heading("Data Quality Summary", "All metrics below are calculated dynamically from the loaded Excel 'Data' sheet.", "🧪")
        q1, q2, q3, q4 = st.columns(4)
        with q1:
            render_glance_tile(f"{quality['completeness_pct']:.2f}%", "Dataset Completeness")
        with q2:
            render_glance_tile(f"{quality['missing_total']}", "Missing Values")
        with q3:
            render_glance_tile(f"{quality['duplicates']}", "Duplicate Records")
        with q4:
            render_glance_tile(f"{quality['total_cells']:,}", "Total Data Cells")

        qc1, qc2 = st.columns([1.2, 1])
        with qc1:
            st.markdown("#### Column Types, Missing Values & Unique Counts")
            st.dataframe(quality["missing_by_col"], width="stretch", hide_index=True, height=380)
        with qc2:
            st.markdown("#### Business Rule Validation Checks")
            st.dataframe(quality["rule_checks"], width="stretch", hide_index=True)
            st.markdown("#### Unique Values in Categorical Columns")
            st.dataframe(quality["cat_summary"], width="stretch", hide_index=True)

        st.markdown("#### Descriptive Statistics (Numeric Columns)")
        st.dataframe(quality["numeric_stats"], width="stretch")

    # Tab 3: Column Dictionary & Service Mapping
    with tab_dict:
        dd = load_data_dictionary(str(excel_path) if excel_path else None)
        mapping = load_service_mapping(str(excel_path) if excel_path else None)

        st.markdown("#### Column Information (from Workbook 'Data Dictionary' Sheet)")
        if not dd.empty:
            st.dataframe(dd, width="stretch", hide_index=True, height=480)
        else:
            fallback = pd.DataFrame({
                "Column Name": df.columns,
                "Data Type": [str(df[c].dtype) for c in df.columns],
                "Example Value": [str(df[c].iloc[0]) for c in df.columns],
            })
            st.dataframe(fallback, width="stretch", hide_index=True)

        st.markdown("#### Service → Service Category Mapping (from Workbook 'Mapping' Sheet)")
        if not mapping.empty:
            st.dataframe(mapping, width="stretch", hide_index=True)

    # Tab 4: KPI Definitions & Read Me Notes
    with tab_notes:
        st.markdown("#### KPI Definitions & Calculation Logic")
        st.dataframe(pd.DataFrame(KPI_DEFINITIONS), width="stretch", hide_index=True)

        notes = load_readme_notes(str(excel_path) if excel_path else None)
        if notes:
            st.markdown("#### Original Workbook 'Read Me' Notes")
            for heading, body in notes:
                with st.expander(heading, expanded=(heading in {"Coverage", "Business rules applied"})):
                    st.write(body)

    render_footer()
