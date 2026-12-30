import sqlite3
import numpy as np
import pandas as pd

np.random.seed(42)
n_patients = 1200

subject_ids = [f"SUBJ-{1001 + i}" for i in range(n_patients)]
arm = np.random.choice(["Drug_A", "Placebo"], size=n_patients, p=[0.5, 0.5])
age = np.random.normal(61, 10, size=n_patients).clip(28, 85).round().astype(int)
sex = np.random.choice(["M", "F"], size=n_patients, p=[0.54, 0.46])
ecog = np.random.choice([0, 1, 2], size=n_patients, p=[0.45, 0.40, 0.15])
biomarker = np.random.choice(["Positive", "Negative"], size=n_patients, p=[0.42, 0.58])
site_region = np.random.choice(["India", "Europe", "North_America"], size=n_patients, p=[0.40, 0.35, 0.25])

# True hazard rate: Drug_A reduces hazard (~35% reduction), higher ECOG/age increases hazard
log_hazard = (
    -0.45 * (arm == "Drug_A").astype(float)
    + 0.35 * ecog
    + 0.015 * (age - 60)
    - 0.25 * ((arm == "Drug_A") & (biomarker == "Positive")).astype(float)
)
scale_months = 28.0 / np.exp(log_hazard)
true_event_time = np.random.weibull(1.25, size=n_patients) * scale_months
censor_time = np.random.uniform(12, 36, size=n_patients)

aval_months = np.minimum(true_event_time, censor_time).round(2)
cnsr = (true_event_time > censor_time).astype(int)  # 0 = Event (Death/Progression), 1 = Censored (CDISC ADaM standard)
event_flag = 1 - cnsr

# ADSL: Subject-Level Analysis Dataset
adsl = pd.DataFrame({
    "USUBJID": subject_ids,
    "ARM": arm,
    "AGE": age,
    "AGEGR1": np.where(age >= 65, ">=65", "<65"),
    "SEX": sex,
    "ECOG": ecog,
    "BIOMARKER": biomarker,
    "REGION": site_region,
})

# ADTTE: Time-to-Event Analysis Dataset
adtte = pd.DataFrame({
    "USUBJID": subject_ids,
    "ARM": arm,
    "PARAMCD": "OS",
    "PARAM": "Overall Survival (Months)",
    "AVAL": aval_months,
    "CNSR": cnsr,
    "EVENT": event_flag,
})

# ADAE: Adverse Events Analysis Dataset
ae_records = []
ae_terms = ["Fatigue", "Nausea", "Neutropenia", "Hypertension", "Hepatotoxicity"]
for uid, trt in zip(subject_ids, arm):
    n_ae = np.random.poisson(1.1 if trt == "Drug_A" else 0.7)
    for _ in range(n_ae):
        grade = np.random.choice([1, 2, 3, 4], p=[0.45, 0.32, 0.18, 0.05])
        ae_records.append({
            "USUBJID": uid,
            "ARM": trt,
            "AEDECOD": np.random.choice(ae_terms),
            "AETOXGR": grade,
            "AESER": "Y" if grade >= 3 else "N",
        })
adae = pd.DataFrame(ae_records)

conn = sqlite3.connect("data/clinical_trial.db")
adsl.to_sql("adsl", conn, if_exists="replace", index=False)
adtte.to_sql("adtte", conn, if_exists="replace", index=False)
adae.to_sql("adae", conn, if_exists="replace", index=False)
conn.close()
print("Created data/clinical_trial.db with ADSL, ADTTE, and ADAE tables!")
