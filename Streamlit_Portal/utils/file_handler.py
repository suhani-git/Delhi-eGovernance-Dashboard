"""Asset discovery and safe file-reading utilities using relative paths."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"


def _find_first(candidates: list[Path]) -> Optional[Path]:
    """Return the first existing file path from a list of candidates."""
    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate
    return None


def _glob_first(folder: Path, patterns: list[str]) -> Optional[Path]:
    """Fallback lookup by pattern inside a folder."""
    if not folder.exists():
        return None
    for pattern in patterns:
        matches = sorted(folder.glob(pattern))
        for match in matches:
            if match.is_file():
                return match
    return None


def get_asset_paths() -> dict[str, Optional[Path]]:
    """Locate real project assets inside assets/ without hardcoding OS paths."""
    dash_dir = ASSETS_DIR / "dashboards"
    data_dir = ASSETS_DIR / "data"
    doc_dir = ASSETS_DIR / "documents"

    pbix = _find_first([
        dash_dir / "Delhi_eGovernance_Dashboard.pbix",
    ]) or _glob_first(dash_dir, ["*.pbix"]) or _glob_first(ASSETS_DIR, ["*.pbix"])

    exec_img = _find_first([
        dash_dir / "executive_overview.png",
    ])
    ops_img = _find_first([
        dash_dir / "operational_analysis.png",
    ])
    perf_img = _find_first([
        dash_dir / "performance_insights.png",
    ])

    excel = _find_first([
        data_dir / "delhi_egov_dataset.xlsx",
        data_dir / "budget_data.xlsx",
    ]) or _glob_first(data_dir, ["*.xlsx"]) or _glob_first(ASSETS_DIR, ["*.xlsx"])

    readme_csv = _find_first([
        data_dir / "delhi_egov_dataset_(3)_csv_version.csv",
    ]) or _glob_first(data_dir, ["*.csv"])

    brd = _find_first([
        doc_dir / "BRD.pdf",
    ]) or _glob_first(doc_dir, ["*BRD*.pdf", "*brd*.pdf"])

    frd = _find_first([
        doc_dir / "FRD_(1).pdf",
        doc_dir / "FRD.pdf",
    ]) or _glob_first(doc_dir, ["*FRD*.pdf", "*frd*.pdf"])

    return {
        "pbix": pbix,
        "executive_screenshot": exec_img,
        "operational_screenshot": ops_img,
        "performance_screenshot": perf_img,
        "excel": excel,
        "readme_csv": readme_csv,
        "brd": brd,
        "frd": frd,
    }


def read_file_bytes(path: Optional[Path]) -> Optional[bytes]:
    """Safely read raw bytes from an existing file."""
    if path is None or not path.exists() or not path.is_file():
        return None
    data = path.read_bytes()
    return data if len(data) > 0 else None


def format_file_size(path: Optional[Path]) -> str:
    """Return a clean human-readable file size."""
    if path is None or not path.exists():
        return "Missing"
    size = path.stat().st_size
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.2f} MB"
