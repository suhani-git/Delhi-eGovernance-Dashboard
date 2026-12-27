"""Cached Excel dataset loading helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd
import streamlit as st

from utils.file_handler import get_asset_paths


@st.cache_data(show_spinner=False)
def load_dataset(excel_path_str: Optional[str] = None) -> pd.DataFrame:
    """Load the primary 'Data' sheet from the original Excel workbook."""
    path = Path(excel_path_str) if excel_path_str else get_asset_paths()["excel"]
    if path is None or not path.exists():
        raise FileNotFoundError(
            "Original Excel dataset not found in assets/data/. "
            "Please place delhi_egov_dataset.xlsx in assets/data/."
        )
    df = pd.read_excel(path, sheet_name="Data")
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
    return df


@st.cache_data(show_spinner=False)
def load_data_dictionary(excel_path_str: Optional[str] = None) -> pd.DataFrame:
    """Load the 'Data Dictionary' sheet from the original Excel workbook."""
    path = Path(excel_path_str) if excel_path_str else get_asset_paths()["excel"]
    if path is None or not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_excel(path, sheet_name="Data Dictionary")
    except ValueError:
        return pd.DataFrame()


@st.cache_data(show_spinner=False)
def load_service_mapping(excel_path_str: Optional[str] = None) -> pd.DataFrame:
    """Load the 'Mapping' sheet from the original Excel workbook."""
    path = Path(excel_path_str) if excel_path_str else get_asset_paths()["excel"]
    if path is None or not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_excel(path, sheet_name="Mapping")
    except ValueError:
        return pd.DataFrame()


@st.cache_data(show_spinner=False)
def load_readme_notes(excel_path_str: Optional[str] = None) -> list[tuple[str, str]]:
    """Load section/note pairs from the 'Read Me' sheet of the Excel workbook."""
    path = Path(excel_path_str) if excel_path_str else get_asset_paths()["excel"]
    if path is None or not path.exists():
        return []
    try:
        raw = pd.read_excel(path, sheet_name="Read Me", header=None)
    except ValueError:
        return []
    notes: list[tuple[str, str]] = []
    for _, row in raw.iterrows():
        key = str(row.iloc[0]).strip() if pd.notna(row.iloc[0]) else ""
        val = str(row.iloc[1]).strip() if len(row) > 1 and pd.notna(row.iloc[1]) else ""
        if key and val:
            notes.append((key, val))
        elif key and not val and len(notes) > 0:
            prev_k, prev_v = notes[-1]
            notes[-1] = (prev_k, f"{prev_v} {key}".strip())
    return notes


@st.cache_data(show_spinner=False)
def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Serialize a DataFrame to UTF-8 CSV bytes for download buttons."""
    export_df = df.copy()
    if "Date" in export_df.columns:
        export_df["Date"] = pd.to_datetime(export_df["Date"]).dt.strftime("%Y-%m-%d")
    return export_df.to_csv(index=False).encode("utf-8")
