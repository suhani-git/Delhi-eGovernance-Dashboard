"""Shared data, asset, styling, and presentation helpers for the portal."""
from __future__ import annotations
from io import BytesIO
from pathlib import Path
from typing import Iterable
import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR, DASHBOARD_DIR, DOCUMENTS_DIR = (PROJECT_ROOT / "data", PROJECT_ROOT / "dashboard", PROJECT_ROOT / "documents")

def apply_portal_style(project_root: Path = PROJECT_ROOT) -> None:
    """Inject the shared stylesheet when available."""
    stylesheet = project_root / "assets" / "styles.css"
    if stylesheet.is_file():
        st.markdown(f"<style>{stylesheet.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def render_sidebar_brand() -> None:
    st.sidebar.markdown("""<div class="sidebar-brand"><div class="brand-mark">🏛️</div><div><span>GOVERNMENT OF NCT DELHI</span><strong>Fiscal Intelligence</strong></div></div><p class="sidebar-note">Citizen Service Performance<br>Analytics Portal</p>""", unsafe_allow_html=True)
    st.sidebar.divider(); st.sidebar.caption("ANALYTICS WORKSPACE  •  FY 2024–2025")

def asset_path(*parts: str) -> Path:
    return PROJECT_ROOT.joinpath(*parts)

def first_existing(paths: Iterable[Path]) -> Path | None:
    return next((path for path in paths if path.is_file()), None)

def dataset_file() -> Path | None:
    excel = DATA_DIR / "budget_data.xlsx"
    if excel.is_file(): return excel
    for csv_file in DATA_DIR.glob("*.csv"):
        try:
            if "Record_ID" in csv_file.read_text(encoding="utf-8-sig", errors="ignore")[:500]: return csv_file
        except OSError: continue
    return None

@st.cache_data(show_spinner="Loading service-performance dataset…")
def load_dataset(path_string: str, modified_time: float) -> pd.DataFrame:
    del modified_time
    path = Path(path_string)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        workbook = pd.ExcelFile(path)
        return pd.read_excel(workbook, sheet_name="Data" if "Data" in workbook.sheet_names else workbook.sheet_names[0])
    return pd.read_csv(path)

def get_dataset() -> tuple[pd.DataFrame | None, Path | None, str | None]:
    source = dataset_file()
    if source is None: return None, None, "The analytical dataset is currently unavailable. Please restore a CSV or Excel file in data/."
    try: return load_dataset(str(source), source.stat().st_mtime), source, None
    except (OSError, ValueError, ImportError) as error: return None, source, f"The dataset could not be read: {error}"

def file_bytes(path: Path) -> bytes | None:
    try: return path.read_bytes() if path.is_file() else None
    except OSError: return None

@st.cache_data(show_spinner=False)
def dataframe_to_excel(dataframe: pd.DataFrame) -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer: dataframe.to_excel(writer, index=False, sheet_name="Data")
    return buffer.getvalue()

def format_file_size(size_bytes: int) -> str:
    return f"{size_bytes / 1024:.1f} KB" if size_bytes < 1024 * 1024 else f"{size_bytes / (1024 * 1024):.2f} MB"

def format_indian_number(value: int | float) -> str:
    """Format whole-number values using Indian digit grouping (for example 8,98,184)."""
    number = int(round(value))
    sign = "-" if number < 0 else ""
    digits = str(abs(number))
    if len(digits) <= 3:
        return f"{sign}{digits}"
    tail = digits[-3:]
    head = digits[:-3]
    groups = []
    while head:
        groups.append(head[-2:])
        head = head[:-2]
    return f"{sign}{','.join(reversed(groups))},{tail}"

def render_page_header(eyebrow: str, title: str, description: str) -> None:
    st.markdown(f"<section class='page-header'><p>{eyebrow}</p><h1>{title}</h1><span>{description}</span></section>", unsafe_allow_html=True)

def render_metric_cards(metrics: list[tuple[str, str, str]]) -> None:
    for column, (label, value, detail) in zip(st.columns(len(metrics)), metrics):
        with column: st.markdown(f"<div class='metric-card'><span>{label}</span><strong>{value}</strong><small>{detail}</small></div>", unsafe_allow_html=True)
