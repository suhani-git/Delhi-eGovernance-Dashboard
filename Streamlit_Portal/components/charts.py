"""Plotly interactive chart builders matching the dark-navy design system."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.calculations import MONTH_ORDER

CHART_BG = "rgba(0,0,0,0)"
GRID_COLOR = "rgba(41, 65, 94, 0.55)"
TEXT_COLOR = "#E2E8F0"
MUTED_COLOR = "#B7C7DA"
PRIMARY = "#2563EB"
ACCENT = "#38BDF8"
PALETTE = ["#2563EB", "#38BDF8", "#60A5FA", "#0EA5E9", "#1D4ED8", "#93C5FD", "#0284C7", "#3B82F6"]


def _apply_theme(fig: go.Figure, title: str, height: int = 340) -> go.Figure:
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color="#FFFFFF", family="Manrope, Inter, sans-serif"), x=0.02),
        paper_bgcolor=CHART_BG,
        plot_bgcolor=CHART_BG,
        font=dict(color=TEXT_COLOR, family="Inter, sans-serif", size=12),
        height=height,
        margin=dict(l=20, r=20, t=48, b=24),
        xaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, tickfont=dict(color=MUTED_COLOR)),
        yaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, tickfont=dict(color=MUTED_COLOR)),
        legend=dict(font=dict(color=MUTED_COLOR), bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#0D2342", bordercolor="#38BDF8", font=dict(color="#FFFFFF")),
    )
    return fig


def make_district_bar_chart(df: pd.DataFrame) -> go.Figure:
    """Horizontal bar chart of total Applications Received by District."""
    agg = (
        df.groupby("District", as_index=False)["Applications Received"]
        .sum()
        .sort_values("Applications Received", ascending=True)
    )
    fig = px.bar(
        agg,
        x="Applications Received",
        y="District",
        orientation="h",
        text_auto=".2s",
        color_discrete_sequence=[PRIMARY],
    )
    fig.update_traces(
        marker_line_width=0,
        textposition="outside",
        textfont=dict(color="#FFFFFF", size=11),
        hovertemplate="<b>%{y}</b><br>Applications: %{x:,.0f}<extra></extra>",
    )
    _apply_theme(fig, "Applications Received by District", height=360)
    fig.update_layout(xaxis_title="", yaxis_title="")
    return fig


def make_service_bar_chart(df: pd.DataFrame) -> go.Figure:
    """Horizontal bar chart of total Applications Received by Service."""
    agg = (
        df.groupby("Service", as_index=False)["Applications Received"]
        .sum()
        .sort_values("Applications Received", ascending=True)
    )
    fig = px.bar(
        agg,
        x="Applications Received",
        y="Service",
        orientation="h",
        text_auto=".2s",
        color_discrete_sequence=[ACCENT],
    )
    fig.update_traces(
        marker_line_width=0,
        textposition="outside",
        textfont=dict(color="#FFFFFF", size=11),
        hovertemplate="<b>%{y}</b><br>Applications: %{x:,.0f}<extra></extra>",
    )
    _apply_theme(fig, "Applications Received by Service", height=340)
    fig.update_layout(xaxis_title="", yaxis_title="")
    return fig


def make_monthly_trend_chart(df: pd.DataFrame) -> go.Figure:
    """Line chart showing monthly Applications Received by Year."""
    if "Year" in df.columns and "Month" in df.columns:
        agg = df.groupby(["Year", "Month"], as_index=False)["Applications Received"].sum()
        agg["Month"] = pd.Categorical(agg["Month"], categories=MONTH_ORDER, ordered=True)
        agg = agg.sort_values(["Year", "Month"])
        agg["Year"] = agg["Year"].astype(str)
        fig = px.line(
            agg,
            x="Month",
            y="Applications Received",
            color="Year",
            markers=True,
            color_discrete_map={"2024": "#60A5FA", "2025": "#38BDF8"},
        )
        fig.update_traces(line=dict(width=2.8), marker=dict(size=6))
        _apply_theme(fig, "Monthly Applications Trend (2024 vs 2025)", height=330)
        fig.update_layout(xaxis_title="", yaxis_title="Applications", xaxis_tickangle=-25)
        return fig
    return go.Figure()


def make_performance_donut_chart(df: pd.DataFrame) -> go.Figure:
    """Donut chart of Applications Received by Performance Status."""
    status_order = ["Needs Improvement", "Average", "Good", "Excellent"]
    agg = df.groupby("Performance Status", as_index=False)["Applications Received"].sum()
    agg["order"] = agg["Performance Status"].map({s: i for i, s in enumerate(status_order)})
    agg = agg.sort_values("order")
    color_map = {
        "Excellent": "#22C55E",
        "Good": "#38BDF8",
        "Average": "#2563EB",
        "Needs Improvement": "#F59E0B",
    }
    fig = go.Figure(
        data=[
            go.Pie(
                labels=agg["Performance Status"],
                values=agg["Applications Received"],
                hole=0.58,
                marker=dict(colors=[color_map.get(s, PRIMARY) for s in agg["Performance Status"]], line=dict(color="#07172F", width=2)),
                textinfo="percent",
                textfont=dict(color="#FFFFFF", size=12),
                hovertemplate="<b>%{label}</b><br>Applications: %{value:,.0f} (%{percent})<extra></extra>",
            )
        ]
    )
    _apply_theme(fig, "Applications by Performance Status (SLA Tier)", height=330)
    fig.update_layout(legend=dict(orientation="h", yanchor="bottom", y=-0.16, xanchor="center", x=0.5))
    return fig


def make_adoption_bar_chart(df: pd.DataFrame) -> go.Figure:
    """Horizontal bar chart of average Digital Adoption % by Service."""
    agg = (
        df.groupby("Service", as_index=False)["Digital Adoption %"]
        .mean()
        .sort_values("Digital Adoption %", ascending=True)
    )
    fig = px.bar(
        agg,
        x="Digital Adoption %",
        y="Service",
        orientation="h",
        text=agg["Digital Adoption %"].map(lambda v: f"{v:.1f}%"),
        color_discrete_sequence=["#0EA5E9"],
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(color="#FFFFFF", size=11),
        hovertemplate="<b>%{y}</b><br>Avg Digital Adoption: %{x:.2f}%<extra></extra>",
    )
    _apply_theme(fig, "Average Digital Adoption % by Service", height=340)
    fig.update_layout(xaxis=dict(range=[0, 102], title=""), yaxis_title="")
    return fig
