"""Dataset profiling, search, and download page."""
import pandas as pd
import streamlit as st
from utils.load_data import dataframe_to_excel, format_file_size, get_dataset, render_metric_cards, render_page_header
render_page_header("DATA EXPLORER", "Dataset Preview", "Inspect the available source data, validate its shape and export the records in a practical format.")
dataframe, source, load_error = get_dataset()
if load_error: st.warning(load_error, icon="⚠️"); st.stop()
render_metric_cards([("Total records", f"{len(dataframe):,}", "Loaded dataset rows"), ("Total columns", str(len(dataframe.columns)), "Available fields"), ("Missing values", f"{int(dataframe.isna().sum().sum()):,}", "Across all columns"), ("Dataset size", format_file_size(source.stat().st_size), source.name)])
with st.expander("Column information", expanded=False):
    column_profile = pd.DataFrame({"Column": dataframe.columns, "Data type": dataframe.dtypes.astype(str).values, "Missing values": dataframe.isna().sum().values, "Unique values": dataframe.nunique(dropna=True).values})
    st.dataframe(column_profile, width="stretch", hide_index=True)
st.markdown("### Search records")
search_term = st.text_input("Search any field", placeholder="Try a district, service, or performance status…", label_visibility="collapsed")
if search_term.strip():
    mask = dataframe.astype(str).apply(lambda column: column.str.contains(search_term, case=False, na=False)); filtered = dataframe.loc[mask.any(axis=1)]
else: filtered = dataframe
st.caption(f"Showing {len(filtered):,} of {len(dataframe):,} records"); st.dataframe(filtered, width="stretch", hide_index=True, height=440)
download_left, download_right = st.columns(2)
with download_left: st.download_button("Download CSV", data=filtered.to_csv(index=False).encode("utf-8"), file_name="delhi_egovernance_service_data.csv", mime="text/csv", width="stretch")
with download_right: st.download_button("Download Excel", data=dataframe_to_excel(filtered), file_name="delhi_egovernance_service_data.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", width="stretch")
