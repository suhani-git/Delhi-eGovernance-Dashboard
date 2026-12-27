# Delhi e-Governance Citizen Service Performance Analytics Portal

An enterprise-styled **Streamlit** web application rebuilding the **Delhi e-Governance Citizen Service Performance Dashboard** Business Analyst Internship portfolio project into a cohesive, interactive analytics portal.

> **Important Data Disclaimer:** The dataset used in this portal is a **representative synthetic dataset** created for educational, internship, and portfolio demonstration purposes. It is **not** official operational data from the Government of Delhi, and this portal is not officially deployed by or connected to any government department.

---

## Author

- **Suhani Gupta**
- Analyst Intern | B.Tech CSE (AI & ML)

---

## Portal Pages (6 Navigation Sections)

1. **🏠 Home** — Hero section, navigation buttons, project introduction, 9 headline KPI cards, Project at a Glance, Key Project Insights (distinguishing supplied metrics vs app-calculated percentages), interactive Plotly executive snapshot, technology stack cards, and author footer.
2. **📊 Dashboard Overview** — Static previews of all three original Power BI report pages (*Executive Overview*, *Operational Analysis*, *Performance Insights*), switchable detail views with insights and recommendations, expandable full-resolution screenshots, interactive companion Plotly charts, and original `.pbix` download.
3. **🗄️ Dataset Overview** — Loads the original Excel workbook (`Data` sheet) with metadata tiles, search, multi-filter interactive table, column selection, row limit control, dynamic Data Quality Report (missing values, duplicates, business rule checks, descriptive stats), original `Data Dictionary` & `Mapping` sheets, KPI definitions, `Read Me` notes, and working `.xlsx` + `.csv` downloads.
4. **📑 Documentation** — Structured summaries grounded strictly in the original `BRD.pdf` (10 pages, v1.0 Draft) and `FRD_(1).pdf` (3 pages), working PDF downloads, and a centralized project files download hub.
5. **⚙️ About Project** — Background, business problem, objectives, scope, 12-stage methodology timeline (plus the clearly marked supplementary SQLite stage), potential business value, limitations, future enhancements, and author profile.
6. **💻 SQL Data Exploration** — Supplementary beginner-friendly SQLite lab (`database/project_data.db`, single table `citizen_services`) with **5 simple SQL queries** using only `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY`, `COUNT`, `SUM`, and `AVG`, live query outputs, Plotly charts, interpretations, and CSV exports.

---

## How SQLite Was Added (Supplementary Enhancement)

- **SQL and SQLite were NOT part of the original internship project.** In the original `FRD_(1).pdf`, SQL database connectivity is explicitly listed under **Future Scope**.
- During this portal rebuild, `utils/database.py` creates a lightweight single-table SQLite database (`database/project_data.db`, table `citizen_services`, 2,112 rows × 19 columns) directly from the original Excel workbook's `Data` sheet without altering the original file.
- Five beginner-friendly SQL queries live in both `sql/queries.sql` and `utils/database.py`:
  1. Applications by district (`SUM`, `COUNT`, `GROUP BY`, `ORDER BY`)
  2. Applications by service (`SUM`, `AVG`, `COUNT`, `GROUP BY`, `ORDER BY`)
  3. Pending applications (`WHERE`, `SUM`, `GROUP BY`, `ORDER BY`)
  4. Average processing time (`AVG`, `COUNT`, `GROUP BY`, `ORDER BY`)
  5. Monthly application records (`COUNT`, `SUM`, `GROUP BY`, `ORDER BY`)
- No joins, subqueries, CTEs, or extra tables are used.

---

## Dataset Coverage Note

- The Excel workbook (`assets/data/delhi_egov_dataset.xlsx`) contains **2,112 rows × 19 columns**, **0 missing values**, and **0 duplicates**.
- It spans **24 monthly periods (Jan 2024 – Dec 2025)** across **11 Delhi districts** and **8 digital services** (`11 × 8 × 24 = 2,112`). Calendar months (12) and quarters (4) repeat across 2024 and 2025, while the original Power BI report titles display `FY 2024–2025`.
- Note on uploaded CSV: `assets/data/delhi_egov_dataset_(3)_csv_version.csv` contains the workbook's `Read Me` notes rather than the 2,112-row table; the portal therefore reads the primary data from `delhi_egov_dataset.xlsx` (`Data` sheet) and generates a full 2,112-row CSV export on demand.

---

## Project Structure

```text
internship DA project/
├── .streamlit/
│   └── config.toml                 # Dark navy theme & disables auto multipage nav
├── app.py                          # Main entrypoint & session-state router
├── requirements.txt                # Lightweight Python dependencies
├── README.md                       # Project documentation
├── assets/
│   ├── dashboards/
│   │   ├── Delhi_eGovernance_Dashboard.pbix
│   │   ├── executive_overview.png
│   │   ├── operational_analysis.png
│   │   └── performance_insights.png
│   ├── data/
│   │   ├── delhi_egov_dataset.xlsx
│   │   └── delhi_egov_dataset_(3)_csv_version.csv
│   └── documents/
│       ├── BRD.pdf
│       └── FRD_(1).pdf
├── components/
│   ├── cards.py                    # KPI, glance, insight, and tech cards
│   ├── charts.py                   # Dark-navy Plotly visual builders
│   ├── footer.py                   # Author attribution & disclaimer
│   ├── header.py                   # Page banners & section headings
│   └── sidebar.py                  # Persistent custom navigation sidebar
├── database/
│   └── project_data.db             # Auto-generated single-table SQLite DB
├── pages/
│   ├── home.py
│   ├── dashboard_overview.py
│   ├── dataset_overview.py
│   ├── documentation.py
│   ├── about_project.py
│   └── sql_exploration.py
├── sql/
│   └── queries.sql                 # 5 beginner-friendly SQL queries
└── utils/
    ├── calculations.py             # KPIs, rates, YoY growth & data quality checks
    ├── data_loader.py              # Cached Excel/CSV loading helpers
    ├── database.py                 # SQLite creation & query runner
    ├── file_handler.py             # Relative-path asset resolver & safe reader
    └── styling.py                  # Enterprise dark-navy CSS design system
```

---

## How to Run Locally

1. Install dependencies (if not already installed):
   ```powershell
   python -m pip install -r requirements.txt
   ```
2. (Optional) Rebuild the SQLite database standalone:
   ```powershell
   python utils/database.py
   ```
3. Launch the Streamlit portal:
   ```powershell
   streamlit run app.py
   ```
4. Open the local URL shown in the terminal (typically `http://localhost:8501`).

---

## Technology Stack

- **Python** — Core language and portal logic
- **Streamlit** — Web application framework and UI
- **Pandas** — Data loading, cleaning, quality checks, and aggregations
- **Plotly** — Interactive dark-theme data visualizations
- **OpenPyXL** — Excel `.xlsx` reading
- **SQLite** — Supplementary single-table database for beginner SQL exploration
- **Custom CSS** — Enterprise dark-navy design system (`Inter` & `Manrope` typography)
- **Git** — Version control
