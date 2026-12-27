"""Persistent enterprise sidebar navigation."""

from __future__ import annotations

import streamlit as st

NAV_ITEMS: list[tuple[str, str]] = [
    ("Home", "🏠  Home"),
    ("Dashboard Overview", "📊  Dashboard Overview"),
    ("Dataset Overview", "🗄️  Dataset Overview"),
    ("Documentation", "📑  Documentation"),
    ("About Project", "⚙️  About Project"),
    ("SQL Data Exploration", "💻  SQL Data Exploration"),
]


def render_sidebar() -> str:
    """Render the persistent sidebar and return the active page key."""
    if "page" not in st.session_state:
        st.session_state["page"] = "Home"

    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="sidebar-logo">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="3" y1="21" x2="21" y2="21"></line>
                        <line x1="5" y1="21" x2="5" y2="10"></line>
                        <line x1="19" y1="21" x2="19" y2="10"></line>
                        <line x1="9" y1="21" x2="9" y2="10"></line>
                        <line x1="15" y1="21" x2="15" y2="10"></line>
                        <polygon points="12 3 2 10 22 10 12 3"></polygon>
                    </svg>
                </div>
                <div>
                    <div class="sidebar-title">DELHI e-GOV ANALYTICS</div>
                    <div class="sidebar-sub">Citizen Service Intelligence Portal</div>
                </div>
            </div>
            <div class="sidebar-section-label">Navigation</div>
            """,
            unsafe_allow_html=True,
        )

        active_page = st.session_state["page"]
        for page_key, label in NAV_ITEMS:
            is_active = page_key == active_page
            if st.button(
                label,
                key=f"nav_{page_key}",
                type="primary" if is_active else "secondary",
                width="stretch",
            ):
                st.session_state["page"] = page_key
                st.rerun()

        st.markdown(
            """
            <div class="sidebar-badge">
                <strong>🎓 Internship Project</strong>
                Delhi e-Governance Citizen Service Performance Analytics · Summer Internship 2026
            </div>
            <div class="sidebar-author">
                <strong>Suhani Gupta</strong>
                Analyst Intern | B.Tech CSE (AI &amp; ML)
            </div>
            """,
            unsafe_allow_html=True,
        )

    return st.session_state["page"]
