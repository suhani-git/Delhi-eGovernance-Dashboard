"""Reusable styled HTML card components."""

from __future__ import annotations

import streamlit as st


def render_kpi_card(label: str, value: str, icon: str, meta: str = "") -> None:
    """Render a premium KPI card."""
    meta_html = f'<div class="kpi-meta">{meta}</div>' if meta else ""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <div class="kpi-label">{label}</div>
                <div class="kpi-icon">{icon}</div>
            </div>
            <div class="kpi-value">{value}</div>
            {meta_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_glance_tile(value: str, label: str) -> None:
    """Render a compact Project-at-a-Glance stat tile."""
    st.markdown(
        f"""
        <div class="glance-tile">
            <div class="glance-val">{value}</div>
            <div class="glance-lbl">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_insight_card(
    badge_text: str,
    badge_class: str,
    metric: str,
    title: str,
    description: str,
) -> None:
    """Render an analytical insight card clearly marking supplied vs calculated metrics."""
    st.markdown(
        f"""
        <div class="insight-card">
            <span class="insight-badge {badge_class}">{badge_text}</span>
            <div class="insight-metric">{metric}</div>
            <div class="insight-title">{title}</div>
            <p class="insight-desc">{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_tech_card(name: str, description: str, badge: str = "") -> None:
    """Render a technology stack card."""
    badge_html = (
        f'<span class="insight-badge badge-supp" style="margin:0;">{badge}</span>'
        if badge
        else ""
    )
    st.markdown(
        f"""
        <div class="tech-card">
            <div class="tech-name"><span>{name}</span>{badge_html}</div>
            <p class="tech-desc">{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
