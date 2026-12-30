# Phase III Clinical Trial Survival & Safety Analytics Platform

An end-to-end biometric and clinical data analytics platform built with **Python**, **SQL**, **R (`survival`)**, and **Power BI**. Designed using **CDISC ADaM-inspired data structures** (`ADSL`, `ADTTE`, `ADAE`), this repository evaluates treatment efficacy (**Drug A vs. Placebo**), handles right-censored patient follow-up, and monitors Grade 3+ Serious Adverse Events (SAEs).

---

## Architecture & Workflow

1. **Clinical Data Engineering (`data/generate_clinical_db.py`):**
   * Simulates a 1,200-patient Phase III randomized controlled trial (`1:1` allocation between `Drug_A` and `Placebo`) stored in SQLite (`data/clinical_trial.db`).
   * Models standard clinical domains: **ADSL** (Subject Demographics & ECOG status), **ADTTE** (Time-to-Event Overall Survival with `CNSR=1` right-censoring), and **ADAE** (Adverse Events & Toxicity Grades 1–4).
2. **Relational SQL Cohort Views (`sql/clinical_views.sql`):**
   * Pre-aggregates arm-level efficacy (`vw_arm_efficacy_summary`), biomarker subgroup survival (`vw_subgroup_biomarker`), and safety toxicity counts (`vw_safety_ae_summary`).
3. **Regulatory Statistical Validation (`r_stats/clinical_survival_analysis.R`):**
   * Estimates non-parametric **Kaplan-Meier overall survival curves S(t)** and executes **Log-Rank hypothesis testing** (`survdiff`).
   * Fits a multivariable **Cox Proportional Hazards model** (`coxph`) adjusting for Age, Sex, ECOG status, and Biomarker profile, validated via **Schoenfeld residuals** (`cox.zph`).
4. **Executive Clinical BI Dashboard (`powerbi/Clinical_Trial_Dashboard.pbix`):**
   * Interactive Power BI dashboard powered by custom **DAX measures** (`Overall Survival Rate %`, `Median Followup (Mos)`, `Grade 3+ SAE Rate %`) with `REGION` and `ECOG` slicers.

---

## Visual Outputs

### 1. R Kaplan-Meier Overall Survival Analysis (`Drug A vs. Placebo`)
![Kaplan-Meier Overall Survival Curve](docs/km_overall_survival.png)

### 2. Power BI Phase III Efficacy & Safety Dashboard
![Power BI Clinical Trial Dashboard](docs/clinical_powerbi_dashboard.png)

---

## Quickstart

```bash
# 1. Generate clinical SQLite database & export SQL views
python data/generate_clinical_db.py
python data/export_views.py

# 2. Run R Kaplan-Meier & CoxPH survival validation
Rscript r_stats/clinical_survival_analysis.R
```
