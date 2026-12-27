"""Reusable portal footer component."""

from __future__ import annotations

import streamlit as st


def render_footer() -> None:
    """Render consistent author attribution and project summary note."""
    st.markdown(
        """
        <div class="portal-footer">
            <div>
                <p class="footer-author-name">👩‍💻 Suhani Gupta</p>
                <p class="footer-author-role">Analyst Intern | B.Tech CSE (AI &amp; ML)</p>
            </div>
            <p class="footer-note">
                Delhi e-Governance Citizen Service Performance Analytics Portal — Summer Internship 2026
                Business Analysis &amp; Business Intelligence Project. Built with Excel, Power BI, Python,
                Pandas, Plotly, Streamlit, and SQLite.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
