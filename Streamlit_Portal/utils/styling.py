"""Enterprise dark-navy design system and custom CSS injection."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "bg_main": "#061326",
    "bg_secondary": "#0A1D38",
    "bg_card": "#0F2747",
    "primary": "#2563EB",
    "accent": "#38BDF8",
    "text": "#FFFFFF",
    "text_muted": "#B7C7DA",
    "light": "#F4F7FB",
    "border": "#213B5D",
    "success": "#22C55E",
    "warning": "#F59E0B",
    "danger": "#EF4444",
}


def inject_custom_css() -> None:
    """Inject consistent dark-blue enterprise styling across the entire Streamlit portal."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap');

        :root {
            --bg-main: #061326;
            --bg-secondary: #0A1D38;
            --bg-card: #0F2747;
            --bg-card-hover: #133056;
            --primary: #2563EB;
            --primary-hover: #1D4ED8;
            --accent: #38BDF8;
            --text-main: #FFFFFF;
            --text-muted: #B7C7DA;
            --border: #213B5D;
            --radius: 14px;
            --radius-sm: 10px;
            --shadow: 0 10px 28px rgba(2, 8, 20, 0.42);
            --shadow-hover: 0 14px 34px rgba(2, 8, 20, 0.58);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            color: var(--text-main);
        }

        .stApp {
            background:
                radial-gradient(circle at 82% 8%, rgba(37, 99, 235, 0.14), transparent 36%),
                radial-gradient(circle at 12% 92%, rgba(56, 189, 248, 0.08), transparent 32%),
                var(--bg-main);
            color: var(--text-main);
        }

        .main .block-container {
            padding-top: 1.35rem;
            padding-bottom: 2.6rem;
            padding-left: 2.1rem;
            padding-right: 2.1rem;
            max-width: 1380px;
        }

        /* Clean chrome */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: rgba(6, 19, 38, 0.88);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(33, 59, 93, 0.55);
            height: 2.75rem;
        }
        [data-testid="stSidebarNav"] {display: none !important;}

        /* Persistent Sidebar (compact so all 6 links fit comfortably) */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0A1D38 0%, #07162B 100%) !important;
            border-right: 1px solid var(--border);
            min-width: 268px !important;
            max-width: 282px !important;
        }
        section[data-testid="stSidebar"] > div {
            padding-top: 0.9rem;
            padding-bottom: 0.9rem;
            padding-left: 0.85rem;
            padding-right: 0.85rem;
        }

        .sidebar-brand {
            display: flex;
            align-items: center;
            gap: 11px;
            padding: 8px 6px 12px 6px;
            border-bottom: 1px solid var(--border);
            margin-bottom: 10px;
        }
        .sidebar-logo {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: linear-gradient(135deg, #2563EB 0%, #0EA5E9 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.45);
        }
        .sidebar-title {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 0.9rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            color: var(--text-main);
            line-height: 1.15;
        }
        .sidebar-sub {
            font-size: 0.7rem;
            color: var(--text-muted);
            margin-top: 2px;
            line-height: 1.25;
        }
        .sidebar-section-label {
            font-size: 0.66rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #7E97B4;
            padding: 2px 8px 5px 8px;
        }
        .sidebar-badge {
            margin-top: 12px;
            padding: 10px 11px;
            background: rgba(15, 39, 71, 0.85);
            border: 1px solid var(--border);
            border-radius: 10px;
            font-size: 0.73rem;
            color: var(--text-muted);
            line-height: 1.4;
        }
        .sidebar-badge strong {
            color: var(--accent);
            font-weight: 600;
            display: block;
            margin-bottom: 2px;
            font-size: 0.75rem;
        }
        .sidebar-author {
            margin-top: 10px;
            padding: 9px 10px 4px 10px;
            border-top: 1px solid var(--border);
            font-size: 0.74rem;
            color: var(--text-muted);
        }
        .sidebar-author strong {
            color: var(--text-main);
            display: block;
            font-size: 0.82rem;
            margin-bottom: 1px;
        }

        /* Sidebar nav buttons */
        section[data-testid="stSidebar"] .stButton {
            margin-bottom: 0 !important;
        }
        section[data-testid="stSidebar"] .stButton > button {
            width: 100%;
            text-align: left !important;
            justify-content: flex-start !important;
            border-radius: 10px !important;
            padding: 0.5rem 0.8rem !important;
            font-size: 0.86rem !important;
            font-weight: 500 !important;
            margin-bottom: 2px !important;
            min-height: 2.35rem !important;
            transition: all 0.16s ease !important;
            border: 1px solid transparent !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
            background-color: transparent !important;
            color: var(--text-muted) !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
            background-color: rgba(15, 39, 71, 0.9) !important;
            color: #FFFFFF !important;
            border-color: var(--border) !important;
            transform: translateX(2px);
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #2563EB 0%, #1D4ED8 100%) !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
            border-color: rgba(56, 189, 248, 0.5) !important;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.38) !important;
        }

        /* Main buttons & download buttons */
        .stButton > button, .stDownloadButton > button {
            border-radius: 10px !important;
            font-weight: 600 !important;
            font-size: 0.86rem !important;
            padding: 0.55rem 1.05rem !important;
            transition: all 0.18s ease !important;
            white-space: nowrap !important;
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
            border: 1px solid rgba(56, 189, 248, 0.45) !important;
            color: #FFFFFF !important;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3) !important;
        }
        .stButton > button[kind="primary"]:hover {
            border-color: var(--accent) !important;
            transform: translateY(-1px);
            box-shadow: 0 6px 18px rgba(37, 99, 235, 0.42) !important;
        }
        .stButton > button[kind="secondary"] {
            background-color: var(--bg-card) !important;
            border: 1px solid var(--border) !important;
            color: var(--text-main) !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background-color: var(--bg-card-hover) !important;
            border-color: var(--accent) !important;
            color: var(--accent) !important;
            transform: translateY(-1px);
        }
        .stDownloadButton > button {
            background: linear-gradient(135deg, #0E315C 0%, #143D73 100%) !important;
            border: 1px solid rgba(56, 189, 248, 0.48) !important;
            color: #FFFFFF !important;
        }
        .stDownloadButton > button:hover {
            background: linear-gradient(135deg, #2563EB 0%, #0EA5E9 100%) !important;
            border-color: var(--accent) !important;
            transform: translateY(-1px);
        }

        /* Page Header Banner */
        .page-header {
            background: linear-gradient(135deg, #0A1D38 0%, #0F2747 100%);
            border: 1px solid var(--border);
            border-left: 4px solid var(--accent);
            border-radius: var(--radius);
            padding: 1.25rem 1.55rem;
            margin-bottom: 1.35rem;
            box-shadow: var(--shadow);
        }
        .page-eyebrow {
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: var(--accent);
            margin-bottom: 0.3rem;
        }
        .page-title-row {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .page-icon-badge {
            width: 42px;
            height: 42px;
            border-radius: 11px;
            background: rgba(37, 99, 235, 0.22);
            border: 1px solid rgba(56, 189, 248, 0.4);
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 1.3rem;
            flex-shrink: 0;
        }
        .page-title {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1.8rem;
            font-weight: 800;
            color: var(--text-main);
            margin: 0;
            line-height: 1.2;
        }
        .page-subtitle {
            font-size: 0.93rem;
            color: var(--text-muted);
            margin-top: 0.45rem;
            line-height: 1.5;
        }

        /* Hero Section */
        .hero-box {
            background:
                radial-gradient(circle at 90% 15%, rgba(56, 189, 248, 0.14), transparent 40%),
                linear-gradient(135deg, #0A1E3B 0%, #0F294D 60%, #091B34 100%);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 2.15rem 2.3rem;
            margin-bottom: 1.25rem;
            box-shadow: var(--shadow);
            position: relative;
            overflow: hidden;
        }
        .hero-box::before {
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #2563EB, #38BDF8, #60A5FA);
        }
        .hero-title-row {
            display: flex;
            align-items: center;
            gap: 14px;
            margin-bottom: 0.65rem;
        }
        .hero-icon-badge {
            width: 50px;
            height: 50px;
            border-radius: 13px;
            background: rgba(37, 99, 235, 0.24);
            border: 1px solid rgba(56, 189, 248, 0.45);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.55rem;
            flex-shrink: 0;
            box-shadow: 0 6px 16px rgba(37, 99, 235, 0.28);
        }
        .hero-title {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 2.15rem;
            font-weight: 800;
            color: #FFFFFF;
            line-height: 1.16;
            margin: 0;
        }
        .hero-subtitle {
            font-size: 1.08rem;
            font-weight: 600;
            color: var(--accent);
            margin: 0 0 0.7rem 0;
        }
        .hero-desc {
            font-size: 0.94rem;
            color: var(--text-muted);
            line-height: 1.65;
            max-width: 840px;
            margin: 0;
        }

        /* Section Headings */
        .section-heading {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1.22rem;
            font-weight: 700;
            color: var(--text-main);
            margin: 1.7rem 0 0.25rem 0;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .section-caption {
            font-size: 0.86rem;
            color: var(--text-muted);
            margin-bottom: 0.95rem;
            line-height: 1.5;
        }

        /* KPI Cards */
        .kpi-card {
            background: linear-gradient(180deg, #102A4C 0%, #0D223F 100%);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.1rem 1.2rem;
            box-shadow: var(--shadow);
            transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 0.85rem;
        }
        .kpi-card:hover {
            transform: translateY(-2px);
            border-color: var(--accent);
            box-shadow: var(--shadow-hover);
        }
        .kpi-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.5rem;
        }
        .kpi-label {
            font-size: 0.76rem;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .kpi-icon {
            width: 34px;
            height: 34px;
            border-radius: 9px;
            background: rgba(37, 99, 235, 0.2);
            border: 1px solid rgba(56, 189, 248, 0.28);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1rem;
        }
        .kpi-value {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1.7rem;
            font-weight: 800;
            color: #FFFFFF;
            line-height: 1.15;
            letter-spacing: -0.01em;
        }
        .kpi-meta {
            font-size: 0.76rem;
            color: var(--accent);
            margin-top: 0.35rem;
            font-weight: 500;
        }

        /* Standard Info / Content Cards */
        .info-card {
            background: linear-gradient(180deg, #102A4C 0%, #0D223F 100%);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.25rem 1.35rem;
            box-shadow: var(--shadow);
            transition: border-color 0.18s ease, transform 0.18s ease;
            margin-bottom: 0.85rem;
            height: 100%;
        }
        .info-card:hover {
            border-color: rgba(56, 189, 248, 0.52);
        }
        .info-card h4 {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 0 0.5rem 0;
        }
        .info-card p, .info-card li {
            font-size: 0.88rem;
            color: var(--text-muted);
            line-height: 1.56;
            margin: 0 0 0.35rem 0;
        }
        .info-card ul {
            padding-left: 1.15rem;
            margin: 0.3rem 0 0 0;
        }

        /* Compact Stat Strip (Project at a Glance) */
        .glance-tile {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 0.9rem 0.85rem;
            text-align: center;
            margin-bottom: 0.65rem;
            transition: border-color 0.18s ease, transform 0.18s ease;
        }
        .glance-tile:hover {
            border-color: var(--accent);
            transform: translateY(-1px);
        }
        .glance-val {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1.3rem;
            font-weight: 800;
            color: var(--accent);
            line-height: 1.2;
        }
        .glance-lbl {
            font-size: 0.74rem;
            color: var(--text-muted);
            margin-top: 0.25rem;
            font-weight: 500;
        }

        /* Insight Card */
        .insight-card {
            background: linear-gradient(180deg, #102A4C 0%, #0D223F 100%);
            border: 1px solid var(--border);
            border-top: 3px solid var(--accent);
            border-radius: 12px;
            padding: 1.05rem 1.15rem;
            margin-bottom: 0.85rem;
            height: 100%;
            box-shadow: var(--shadow);
        }
        .insight-badge {
            display: inline-block;
            font-size: 0.67rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            padding: 2px 8px;
            border-radius: 999px;
            margin-bottom: 0.45rem;
        }
        .badge-supplied {
            background: rgba(37, 99, 235, 0.25);
            color: #93C5FD;
            border: 1px solid rgba(37, 99, 235, 0.5);
        }
        .badge-calc {
            background: rgba(56, 189, 248, 0.18);
            color: #7DD3FC;
            border: 1px solid rgba(56, 189, 248, 0.45);
        }
        .badge-supp {
            background: rgba(245, 158, 11, 0.16);
            color: #FCD34D;
            border: 1px solid rgba(245, 158, 11, 0.45);
        }
        .insight-metric {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1.56rem;
            font-weight: 800;
            color: #FFFFFF;
            margin: 0.15rem 0 0.2rem 0;
        }
        .insight-title {
            font-size: 0.87rem;
            font-weight: 600;
            color: #E2E8F0;
            margin-bottom: 0.28rem;
        }
        .insight-desc {
            font-size: 0.8rem;
            color: var(--text-muted);
            line-height: 1.48;
            margin: 0;
        }

        /* Tech Stack Card */
        .tech-card {
            background: linear-gradient(180deg, #102A4C 0%, #0D223F 100%);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.8rem;
            transition: transform 0.18s ease, border-color 0.18s ease;
            height: 100%;
            box-shadow: var(--shadow);
        }
        .tech-card:hover {
            transform: translateY(-2px);
            border-color: var(--accent);
        }
        .tech-name {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 0.95rem;
            font-weight: 700;
            color: #FFFFFF;
            margin-bottom: 0.35rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 6px;
        }
        .tech-desc {
            font-size: 0.8rem;
            color: var(--text-muted);
            line-height: 1.48;
            margin: 0;
        }

        /* Info Banner */
        .info-banner {
            background: rgba(37, 99, 235, 0.11);
            border: 1px solid rgba(56, 189, 248, 0.32);
            border-left: 4px solid var(--accent);
            border-radius: 10px;
            padding: 0.85rem 1.1rem;
            font-size: 0.85rem;
            color: #E2E8F0;
            line-height: 1.5;
            margin: 0.8rem 0;
        }
        .info-banner strong {
            color: var(--accent);
        }

        /* SQL code blocks — high-contrast dark navy */
        div[data-testid="stCodeBlock"] pre {
            background: #071529 !important;
            border: 1px solid #234169 !important;
            border-left: 3px solid #38BDF8 !important;
            border-radius: 10px !important;
            color: #E2E8F0 !important;
        }

        /* Methodology Timeline */
        .timeline-step {
            background: linear-gradient(180deg, #102A4C 0%, #0D223F 100%);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 0.92rem 1.08rem;
            margin-bottom: 0.7rem;
            display: flex;
            gap: 13px;
            align-items: flex-start;
            transition: border-color 0.18s ease, transform 0.18s ease;
        }
        .timeline-step:hover {
            border-color: var(--accent);
            transform: translateX(2px);
        }
        .step-num {
            width: 30px;
            height: 30px;
            border-radius: 8px;
            background: linear-gradient(135deg, #2563EB 0%, #0EA5E9 100%);
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.8rem;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .step-num-supp {
            background: rgba(245, 158, 11, 0.22);
            color: #FCD34D;
            border: 1px solid rgba(245, 158, 11, 0.5);
        }
        .step-title {
            font-weight: 700;
            font-size: 0.91rem;
            color: #FFFFFF;
            margin-bottom: 2px;
        }
        .step-desc {
            font-size: 0.81rem;
            color: var(--text-muted);
            line-height: 1.45;
            margin: 0;
        }

        /* SQL Concept Chip */
        .chip {
            display: inline-block;
            background: rgba(37, 99, 235, 0.22);
            border: 1px solid rgba(56, 189, 248, 0.38);
            color: #93C5FD;
            font-size: 0.71rem;
            font-weight: 600;
            padding: 2px 8px;
            border-radius: 6px;
            margin-right: 5px;
            margin-bottom: 4px;
            font-family: 'JetBrains Mono', 'Consolas', monospace;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: var(--bg-secondary);
            padding: 6px;
            border-radius: 12px;
            border: 1px solid var(--border);
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 8px;
            padding: 8px 18px;
            color: var(--text-muted);
            font-weight: 600;
            font-size: 0.87rem;
            border: none;
            background: transparent;
        }
        .stTabs [aria-selected="true"] {
            background: linear-gradient(90deg, #2563EB 0%, #1D4ED8 100%) !important;
            color: #FFFFFF !important;
        }
        .stTabs [data-baseweb="tab-highlight"] {
            display: none;
        }

        /* Expanders */
        div[data-testid="stExpander"] {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 12px;
            overflow: hidden;
            margin-bottom: 0.75rem;
        }
        div[data-testid="stExpander"] summary {
            color: #FFFFFF !important;
            font-weight: 600;
            font-size: 0.89rem;
        }

        /* Dataframes */
        div[data-testid="stDataFrame"] {
            border: 1px solid var(--border);
            border-radius: 12px;
            overflow: hidden;
        }

        /* Screenshot frame */
        .screenshot-frame {
            background: #FFFFFF;
            border: 2px solid var(--border);
            border-radius: 12px;
            padding: 8px;
            box-shadow: var(--shadow);
        }

        /* Footer */
        .portal-footer {
            margin-top: 2.3rem;
            padding: 1.3rem 1.5rem;
            background: linear-gradient(135deg, #0A1D38 0%, #0F2747 100%);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
        }
        .footer-author-name {
            font-family: 'Manrope', 'Inter', sans-serif;
            font-size: 1rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0;
        }
        .footer-author-role {
            font-size: 0.82rem;
            color: var(--accent);
            margin: 2px 0 0 0;
        }
        .footer-note {
            font-size: 0.8rem;
            color: var(--text-muted);
            max-width: 560px;
            line-height: 1.5;
            margin: 0;
        }

        @media (max-width: 900px) {
            .main .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .hero-box {
                padding: 1.45rem 1.25rem;
            }
            .hero-title {
                font-size: 1.55rem;
            }
            .page-title {
                font-size: 1.4rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
