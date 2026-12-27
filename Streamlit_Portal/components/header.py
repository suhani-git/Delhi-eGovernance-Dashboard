"""Reusable page header banner component."""

from __future__ import annotations

import streamlit as st


def render_page_header(eyebrow: str, title: str, subtitle: str, icon: str = "") -> None:
    """Render a consistent enterprise header banner with an icon beside the page title."""
    icon_html = f'<span class="page-icon-badge">{icon}</span>' if icon else ""
    st.markdown(
        f"""
        <div class="page-header">
            <div class="page-eyebrow">{eyebrow}</div>
            <div class="page-title-row">
                {icon_html}
                <h1 class="page-title">{title}</h1>
            </div>
            <div class="page-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, caption: str = "", icon: str = "") -> None:
    """Render a clean section title with optional icon and caption."""
    prefix = f"{icon} " if icon else ""
    caption_html = f'<div class="section-caption">{caption}</div>' if caption else ""
    st.markdown(
        f"""
        <div class="section-heading">{prefix}{title}</div>
        {caption_html}
        """,
        unsafe_allow_html=True,
    )
