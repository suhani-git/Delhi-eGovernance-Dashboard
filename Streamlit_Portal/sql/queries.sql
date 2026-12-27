-- =====================================================================
-- Delhi e-Governance Citizen Service Performance Analytics Portal
-- Supplementary SQLite Exploration Queries (Beginner-Friendly)
-- =====================================================================
-- Note: SQL / SQLite was NOT used in the original internship project.
-- These five simple queries were added as a supplementary enhancement
-- during the portal rebuild using a single table: citizen_services
-- Concepts used: SELECT, WHERE, GROUP BY, ORDER BY, COUNT, SUM, AVG
-- =====================================================================

-- 1. Number of applications by district
SELECT
    "District",
    SUM("Applications Received") AS total_applications_received,
    SUM("Applications Completed") AS total_applications_completed,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "District"
ORDER BY total_applications_received DESC;

-- 2. Number of applications by service
SELECT
    "Service",
    SUM("Applications Received") AS total_applications_received,
    ROUND(AVG("Digital Adoption %"), 2) AS avg_digital_adoption_pct,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "Service"
ORDER BY total_applications_received DESC;

-- 3. Pending applications across services (filtered for records with pending > 0)
SELECT
    "Service",
    SUM("Pending Applications") AS total_pending_applications,
    SUM("Applications Received") AS total_applications_received
FROM citizen_services
WHERE "Pending Applications" > 0
GROUP BY "Service"
ORDER BY total_pending_applications DESC;

-- 4. Average processing time by service
SELECT
    "Service",
    ROUND(AVG("Average Processing Days"), 2) AS avg_processing_days,
    ROUND(AVG("SLA Compliance %"), 2) AS avg_sla_compliance_pct,
    COUNT(*) AS record_count
FROM citizen_services
GROUP BY "Service"
ORDER BY avg_processing_days DESC;

-- 5. Monthly application records
SELECT
    "Year",
    "Month",
    COUNT(*) AS record_count,
    SUM("Applications Received") AS total_applications_received,
    SUM("Applications Completed") AS total_applications_completed
FROM citizen_services
GROUP BY "Year", "Month"
ORDER BY "Year", MIN("Date");
