DROP VIEW IF EXISTS vw_arm_efficacy_summary;
CREATE VIEW vw_arm_efficacy_summary AS
SELECT
    s.ARM,
    COUNT(DISTINCT s.USUBJID) AS Total_Patients,
    ROUND(AVG(s.AGE), 1) AS Mean_Age,
    SUM(t.EVENT) AS Total_Events,
    SUM(t.CNSR) AS Censored_Patients,
    ROUND(100.0 * SUM(t.EVENT) / COUNT(*), 2) AS Event_Rate_Pct,
    ROUND(AVG(t.AVAL), 2) AS Mean_Followup_Months
FROM adsl s
JOIN adtte t ON s.USUBJID = t.USUBJID
GROUP BY s.ARM;

DROP VIEW IF EXISTS vw_subgroup_biomarker;
CREATE VIEW vw_subgroup_biomarker AS
SELECT
    s.BIOMARKER,
    s.ARM,
    COUNT(*) AS Subjects,
    SUM(t.EVENT) AS Events,
    ROUND(100.0 * SUM(t.EVENT) / COUNT(*), 2) AS Event_Rate_Pct,
    ROUND(AVG(t.AVAL), 2) AS Avg_Survival_Months
FROM adsl s
JOIN adtte t ON s.USUBJID = t.USUBJID
GROUP BY s.BIOMARKER, s.ARM;

DROP VIEW IF EXISTS vw_safety_ae_summary;
CREATE VIEW vw_safety_ae_summary AS
SELECT
    ARM,
    AEDECOD AS Adverse_Event,
    COUNT(*) AS Total_Occurrences,
    SUM(CASE WHEN AETOXGR >= 3 THEN 1 ELSE 0 END) AS Grade_3_Plus_Events
FROM adae
GROUP BY ARM, AEDECOD;
