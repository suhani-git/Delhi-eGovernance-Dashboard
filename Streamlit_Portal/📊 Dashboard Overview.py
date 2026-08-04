"""Power BI dashboard catalogue page."""
import streamlit as st
from utils.load_data import asset_path, file_bytes, get_dataset, render_metric_cards, render_page_header
render_page_header("ANALYTICS CATALOGUE", "Dashboard Overview", "Three complementary Power BI views provide a concise route from service demand to operational action.")
power_bi_file = asset_path("dashboard", "Delhi_eGovernance_Dashboard.pbix")
power_bi_bytes = file_bytes(power_bi_file)
if power_bi_bytes is not None:
    st.download_button(
        "Download the Power BI Dashboard (.pbix)",
        power_bi_bytes,
        file_name=power_bi_file.name,
        mime="application/octet-stream",
        width="content",
    )
else:
    st.info("The Power BI source file is currently unavailable.")

dataframe, _, load_error = get_dataset()
if load_error: st.warning(load_error, icon="⚠️")
else: render_metric_cards([("Reporting records", f"{len(dataframe):,}", "Monthly district-service observations"), ("Districts", str(dataframe['District'].nunique()), "Geographic coverage"), ("Services", str(dataframe['Service'].nunique()), "Digital services tracked"), ("Time horizon", "24 months", "Jan 2024 to Dec 2025")])
dashboard_pages = [("01", "Executive Overview", "A high-level command view of applications, satisfaction, digital adoption, resolution time and SLA performance. Service, district and month trends make demand patterns immediately visible.", "dashboard 1.png", ["Executive KPI summary", "District and service distribution", "Monthly application trend"]), ("02", "Operational Analysis", "A detailed comparison of service volume, district demand, adoption and the relationship between resolution time and citizen satisfaction.", "dashboard 2.png", ["Demand comparison", "Adoption by service", "Operational performance relationship"]), ("03", "Performance Insights", "A focused summary of performance-status distribution, satisfaction benchmarks and practical recommendations for service improvement.", "dashboad 3.png", ["Performance status", "Satisfaction benchmarks", "Actionable recommendations"])]
for number, title, description, filename, highlights in dashboard_pages:
    image_path = asset_path("dashboard", "screenshot", filename)
    st.markdown(f"<div class='dashboard-heading'><span>{number}</span><div><h2>{title}</h2><p>{description}</p></div></div>", unsafe_allow_html=True)
    if image_path.is_file(): st.image(str(image_path), caption=f"Power BI • {title}", width="stretch")
    else: st.info(f"The {title} visual is not available in the dashboard screenshot folder.", icon="ℹ️")
    st.markdown("<div class='insight-chips'>" + "".join(f"<span>{item}</span>" for item in highlights) + "</div>", unsafe_allow_html=True)
