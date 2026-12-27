"""Main entrypoint for the Delhi e-Governance Citizen Service Performance Analytics Portal."""

from __future__ import annotations

import streamlit as st

from components.sidebar import render_sidebar
from pages.about_project import render_about_project
from pages.dashboard_overview import render_dashboard_overview
from pages.dataset_overview import render_dataset_overview
from pages.documentation import render_documentation
from pages.home import render_home
from pages.sql_exploration import render_sql_exploration
from utils.data_loader import load_dataset
from utils.file_handler import get_asset_paths
from utils.styling import inject_custom_css

st.set_page_config(
    page_title="Delhi e-Governance Analytics Portal",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main() -> None:
    inject_custom_css()
    active_page = render_sidebar()

    assets = get_asset_paths()
    excel_path = assets["excel"]

    # Documentation and About pages can still render even if Excel is missing
    if active_page == "Documentation":
        render_documentation()
        return
    if active_page == "About Project":
        render_about_project()
        return

    try:
        df = load_dataset(str(excel_path) if excel_path else None)
    except FileNotFoundError as err:
        st.error(str(err))
        st.info(
            "Expected file location: `assets/data/delhi_egov_dataset.xlsx` "
            "(containing the `Data` sheet)."
        )
        return
    except Exception as exc:
        st.error(f"Unable to load the project dataset: {exc}")
        return

    if active_page == "Home":
        render_home(df)
    elif active_page == "Dashboard Overview":
        render_dashboard_overview(df)
    elif active_page == "Dataset Overview":
        render_dataset_overview(df)
    elif active_page == "SQL Data Exploration":
        render_sql_exploration(df)
    else:
        render_home(df)


if __name__ == "__main__":
    main()
