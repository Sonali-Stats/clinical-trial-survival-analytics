import sqlite3
import pandas as pd

conn = sqlite3.connect("data/clinical_trial.db")
with open("sql/clinical_views.sql", "r") as f:
    conn.executescript(f.read())

# Export joined patient-level table + aggregated views
master_df = pd.read_sql_query("""
    SELECT s.*, t.AVAL, t.CNSR, t.EVENT
    FROM adsl s JOIN adtte t ON s.USUBJID = t.USUBJID
""", conn)
master_df.to_csv("data/clinical_master.csv", index=False)

for view in ["vw_arm_efficacy_summary", "vw_subgroup_biomarker", "vw_safety_ae_summary"]:
    pd.read_sql_query(f"SELECT * FROM {view}", conn).to_csv(f"data/{view}.csv", index=False)

pd.read_sql_query("SELECT * FROM adae", conn).to_csv("data/adae_events.csv", index=False)
conn.close()
print("SQL views executed and CSVs exported to data/!")
