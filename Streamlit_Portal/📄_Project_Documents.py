"""Download centre for project artefacts."""

import streamlit as st

from utils.load_data import asset_path, file_bytes, format_file_size, render_page_header


render_page_header(
    "PROJECT RESOURCES",
    "Documents and Downloads",
    "Read a short summary first, then download the original project file when required.",
)

requirements = [
    (
        "Business Requirements Document (BRD)",
        "BRD.pdf",
        "PDF",
        "The BRD explains the business need for a central citizen-service dashboard. It focuses on analysing application volume, completion and pending cases, processing time, SLA compliance, complaints, citizen satisfaction and digital adoption across services and districts.",
    ),
    (
        "Functional Requirements Document (FRD)",
        "FRD (1).pdf",
        "PDF",
        "The FRD defines the functional scope: three Power BI dashboard pages, filters for year, district and service, KPI cards, service and district comparisons, insight recommendations, portal navigation and downloadable project files.",
    ),
]

st.markdown("### Requirements documents")
for title, filename, file_type, summary in requirements:
    path = asset_path("documents", filename)
    content = file_bytes(path)
    st.markdown(
        f"<div class='document-summary'><span>{file_type}</span><h3>{title}</h3><p>{summary}</p></div>",
        unsafe_allow_html=True,
    )
    if content is not None:
        st.download_button(
            f"Download {file_type}: {title}",
            content,
            file_name=filename,
            mime="application/pdf",
            key=f"download-{filename}",
            width="stretch",
        )
    else:
        st.button("Document unavailable", key=f"missing-{filename}", disabled=True, width="stretch")

st.markdown("### Dashboard and dataset files")
documents = [
    ("Power BI Dashboard", "Delhi_eGovernance_Dashboard.pbix", "PBIX", "Open the interactive report in Power BI Desktop."),
    ("Excel Dataset", "budget_data.xlsx", "XLSX", "Workbook containing the data, dictionary and service mapping."),
    ("CSV Dataset Notes", "budget_data.csv", "CSV", "Dataset scope, validation notes and business rules."),
]
for index in range(0, len(documents), 2):
    columns = st.columns(2, gap="large")
    for column, (title, filename, file_type, description) in zip(columns, documents[index : index + 2]):
        path = asset_path("dashboard", filename) if filename.endswith(".pbix") else asset_path("data", filename)
        content = file_bytes(path)
        with column:
            meta = f"{file_type} | {format_file_size(path.stat().st_size)}" if content is not None else f"{file_type} | Unavailable"
            st.markdown(f"<div class='document-card'><span>{file_type}</span><h3>{title}</h3><p>{description}</p><small>{meta}</small></div>", unsafe_allow_html=True)
            if content is not None:
                st.download_button(f"Download {file_type}", content, file_name=filename, mime="application/octet-stream", key=f"download-{filename}", width="stretch")
            else:
                st.button("File unavailable", key=f"missing-{filename}", disabled=True, width="stretch")
