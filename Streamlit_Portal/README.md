# Government Fiscal Intelligence Portal

Professional Streamlit portal for exploring representative Delhi e-Governance citizen-service performance data, Power BI dashboard views, and supporting project artefacts.

## Features

- Executive landing page with data-backed KPIs and portal context
- Dashboard catalogue for executive, operational, and insight views
- Cached Excel/CSV data loading with friendly missing-file handling
- Searchable dataset preview, column profiling, and CSV/XLSX exports
- Download centre for requirements documents, Power BI report, and datasets
- Responsive blue-and-white government analytics interface

## Project structure

```text
internship project/
├── app.py
├── assets/styles.css
├── dashboard/
│   ├── Delhi_eGovernance_Dashboard.pbix
│   └── screenshot/
├── data/
├── documents/
├── pages/
└── utils/load_data.py
```

## Installation and local run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL displayed by Streamlit. The portal uses paths relative to its project root, so it can be started from any working directory.

## Dependencies

- Streamlit - interactive portal
- Pandas - dataset loading, profiling, and exports
- OpenPyXL - Excel workbook support

## Dashboard screenshots

The Power BI views displayed by the Dashboard Overview page are stored in `dashboard/screenshot/`. If an image is unavailable, the page keeps running and shows an informative status message.

## Future improvements

- Governed live-data integration and refresh scheduling
- Authentication and role-based access
- Automated performance alerts and district drill-through views
- Accessibility and multilingual enhancements
