"""KPI constants, calculated metrics, and data-quality computations."""

from __future__ import annotations

from typing import Any

import pandas as pd

MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

# Project metrics explicitly supplied for the Home KPI overview.
# All values match the underlying Excel dataset 'Data' sheet.
SUPPLIED_KPIS: dict[str, Any] = {
    "applications_received": 898_184,
    "applications_completed": 840_657,
    "pending_applications": 57_527,
    "avg_processing_days": 5.94,
    "sla_compliance_pct": 91.56,
    "citizen_satisfaction": 4.25,
    "complaints_received": 27_984,
    "complaints_resolved": 24_524,
    "digital_adoption_pct": 75.09,
}

KPI_DEFINITIONS: list[dict[str, str]] = [
    {
        "kpi": "Applications Received",
        "formula": "SUM('Applications Received')",
        "meaning": "Total citizen service requests submitted across districts and services.",
    },
    {
        "kpi": "Applications Completed",
        "formula": "SUM('Applications Completed')",
        "meaning": "Total submitted applications successfully processed and closed.",
    },
    {
        "kpi": "Pending Applications",
        "formula": "Received − Completed",
        "meaning": "Open application backlog awaiting completion within the reporting month.",
    },
    {
        "kpi": "Application Completion Rate",
        "formula": "(Completed ÷ Received) × 100",
        "meaning": "Share of total submitted applications completed in the period.",
    },
    {
        "kpi": "Average Processing Days",
        "formula": "AVG('Average Processing Days')",
        "meaning": "Mean turnaround time in days to process a citizen application (range: 2.5–12.0 days).",
    },
    {
        "kpi": "SLA Compliance %",
        "formula": "AVG('SLA Compliance %')",
        "meaning": "Average percentage of applications processed within the Service Level Agreement target.",
    },
    {
        "kpi": "Performance Status",
        "formula": "≥96 Excellent | ≥93 Good | ≥90 Average | <90 Needs Improvement",
        "meaning": "Formula-driven SLA performance tier classifying each monthly district-service record.",
    },
    {
        "kpi": "Citizen Satisfaction (1–5)",
        "formula": "AVG('Citizen Satisfaction (1-5)')",
        "meaning": "Average citizen feedback rating on a 1.0 to 5.0 scale.",
    },
    {
        "kpi": "Complaints Received / Resolved",
        "formula": "SUM('Complaints Received') & SUM('Complaints Resolved')",
        "meaning": "Volume of grievances logged and closed; Resolution Rate = (Resolved ÷ Received) × 100.",
    },
    {
        "kpi": "Resolution Time (Days)",
        "formula": "AVG('Resolution Time')",
        "meaning": "Mean number of days taken to resolve a citizen complaint (distinct from processing days).",
    },
    {
        "kpi": "Digital Adoption %",
        "formula": "AVG('Digital Adoption %')",
        "meaning": "Average share of citizens accessing a service via digital channels.",
    },
]


def compute_dataset_kpis(df: pd.DataFrame) -> dict[str, Any]:
    """Calculate exact metrics directly from the loaded DataFrame."""
    apps_rec = int(df["Applications Received"].sum())
    apps_comp = int(df["Applications Completed"].sum())
    apps_pend = int(df["Pending Applications"].sum())
    comp_rec = int(df["Complaints Received"].sum())
    comp_res = int(df["Complaints Resolved"].sum())

    completion_rate = (apps_comp / apps_rec * 100) if apps_rec else 0.0
    pending_rate = (apps_pend / apps_rec * 100) if apps_rec else 0.0
    complaint_res_rate = (comp_res / comp_rec * 100) if comp_rec else 0.0
    complaint_ratio = (comp_rec / apps_rec * 100) if apps_rec else 0.0

    return {
        "applications_received": apps_rec,
        "applications_completed": apps_comp,
        "pending_applications": apps_pend,
        "avg_processing_days": float(df["Average Processing Days"].mean()),
        "avg_resolution_time": float(df["Resolution Time"].mean()),
        "sla_compliance_pct": float(df["SLA Compliance %"].mean()),
        "citizen_satisfaction": float(df["Citizen Satisfaction (1-5)"].mean()),
        "complaints_received": comp_rec,
        "complaints_resolved": comp_res,
        "digital_adoption_pct": float(df["Digital Adoption %"].mean()),
        "completion_rate": completion_rate,
        "pending_rate": pending_rate,
        "complaint_resolution_rate": complaint_res_rate,
        "complaint_to_app_ratio": complaint_ratio,
        "records": int(len(df)),
        "columns": int(df.shape[1]),
        "districts": int(df["District"].nunique()),
        "services": int(df["Service"].nunique()),
        "months_unique": int(df["Month"].nunique()),
        "date_periods": int(df["Date"].nunique()) if "Date" in df.columns else 0,
        "quarters": int(df["Quarter"].nunique()) if "Quarter" in df.columns else 0,
        "years": sorted(df["Year"].unique().tolist()) if "Year" in df.columns else [],
    }


def compute_data_quality_report(df: pd.DataFrame) -> dict[str, Any]:
    """Compute actual completeness, missing values, duplicates, and types."""
    total_cells = int(df.shape[0] * df.shape[1])
    missing_total = int(df.isna().sum().sum())
    duplicates = int(df.duplicated().sum())
    completeness_pct = ((total_cells - missing_total) / total_cells * 100) if total_cells else 0.0

    missing_by_col = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [str(df[c].dtype) for c in df.columns],
        "Missing Values": [int(df[c].isna().sum()) for c in df.columns],
        "Missing %": [round(float(df[c].isna().mean() * 100), 2) for c in df.columns],
        "Unique Values": [int(df[c].nunique(dropna=True)) for c in df.columns],
    })

    cat_cols = [c for c in ["Month", "Quarter", "District", "Service", "Service Category", "Performance Status"] if c in df.columns]
    cat_summary = [
        {
            "Column": c,
            "Unique Count": int(df[c].nunique()),
            "Sample Values": ", ".join(map(str, sorted(df[c].dropna().unique().tolist())[:5]))
            + (" ..." if df[c].nunique() > 5 else ""),
        }
        for c in cat_cols
    ]

    # Business rule sanity checks matching the workbook's Read Me validation rules
    rule_checks = [
        {
            "Rule": "Completed ≤ Received",
            "Violations": int((df["Applications Completed"] > df["Applications Received"]).sum()),
        },
        {
            "Rule": "Pending = Received − Completed",
            "Violations": int((df["Pending Applications"] != (df["Applications Received"] - df["Applications Completed"])).sum()),
        },
        {
            "Rule": "Complaints Resolved ≤ Complaints Received",
            "Violations": int((df["Complaints Resolved"] > df["Complaints Received"]).sum()),
        },
        {
            "Rule": "SLA Compliance % within 85%–99%",
            "Violations": int(((df["SLA Compliance %"] < 85) | (df["SLA Compliance %"] > 99)).sum()),
        },
        {
            "Rule": "Citizen Satisfaction within 3.8–4.8",
            "Violations": int(((df["Citizen Satisfaction (1-5)"] < 3.8) | (df["Citizen Satisfaction (1-5)"] > 4.8)).sum()),
        },
        {
            "Rule": "Average Processing Days within 2.5–12.0",
            "Violations": int(((df["Average Processing Days"] < 2.5) | (df["Average Processing Days"] > 12.0)).sum()),
        },
    ]

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "total_cells": total_cells,
        "missing_total": missing_total,
        "duplicates": duplicates,
        "completeness_pct": completeness_pct,
        "missing_by_col": missing_by_col,
        "cat_summary": pd.DataFrame(cat_summary),
        "rule_checks": pd.DataFrame(rule_checks),
        "numeric_stats": df.select_dtypes(include="number").describe().T.round(2),
    }


def compute_yoy_growth(df: pd.DataFrame) -> dict[str, Any]:
    """Compute Year-over-Year application and SLA changes when 2024 & 2025 exist."""
    if "Year" not in df.columns:
        return {}
    by_year = df.groupby("Year").agg(
        apps=("Applications Received", "sum"),
        pending=("Pending Applications", "sum"),
        sla=("SLA Compliance %", "mean"),
        adopt=("Digital Adoption %", "mean"),
        sat=("Citizen Satisfaction (1-5)", "mean"),
    )
    if 2024 not in by_year.index or 2025 not in by_year.index:
        return {}
    apps_2024 = float(by_year.loc[2024, "apps"])
    apps_2025 = float(by_year.loc[2025, "apps"])
    yoy_pct = ((apps_2025 - apps_2024) / apps_2024 * 100) if apps_2024 else 0.0
    return {
        "apps_2024": int(apps_2024),
        "apps_2025": int(apps_2025),
        "apps_yoy_pct": yoy_pct,
        "pending_2024": int(by_year.loc[2024, "pending"]),
        "pending_2025": int(by_year.loc[2025, "pending"]),
        "sla_2024": float(by_year.loc[2024, "sla"]),
        "sla_2025": float(by_year.loc[2025, "sla"]),
        "adopt_2024": float(by_year.loc[2024, "adopt"]),
        "adopt_2025": float(by_year.loc[2025, "adopt"]),
        "sat_2024": float(by_year.loc[2024, "sat"]),
        "sat_2025": float(by_year.loc[2025, "sat"]),
    }
