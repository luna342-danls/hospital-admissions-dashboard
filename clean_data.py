"""
Cleans the synthetic healthcare dataset.
Input:  data/healthcare_dataset.csv  (from Kaggle, not included in this repo)
Output: data/cleaned_healthcare.csv
Rule: no values are invented. Invalid values become missing, not "fixed".
"""

import pandas as pd
import numpy as np

RAW = "data/healthcare_dataset.csv"
OUT = "data/cleaned_healthcare.csv"

df = pd.read_csv(RAW)
report = {}
report["rows_raw"] = len(df)

text_cols = ["Name", "Gender", "Blood Type", "Medical Condition", "Doctor",
             "Hospital", "Insurance Provider", "Admission Type",
             "Medication", "Test Results"]

# 1. Remove extra spaces in text columns
report["cells_with_extra_spaces"] = int(
    sum((df[c] != df[c].str.strip()).sum() for c in text_cols))
for c in text_cols:
    df[c] = df[c].str.strip()

# 2. Duplicates (no ID column, so a duplicate = all columns identical)
report["duplicate_rows_removed"] = int(df.duplicated().sum())
df = df.drop_duplicates()

# 3. Convert dates
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"], errors="coerce")
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"], errors="coerce")
report["invalid_dates"] = int(
    df[["Date of Admission", "Discharge Date"]].isna().sum().sum())

# 4. Negative billing is invalid: set to missing, keep the row
bad = df["Billing Amount"] < 0
report["negative_billing_set_to_missing"] = int(bad.sum())
df.loc[bad, "Billing Amount"] = np.nan

# 5. Length of stay, and a check for impossible stays
stay = (df["Discharge Date"] - df["Date of Admission"]).dt.days
report["discharge_before_admission"] = int((stay < 0).sum())
df["Length of Stay"] = stay.where(stay >= 0)

# 6. New fields for analysis
report["age_out_of_range"] = int(((df["Age"] < 0) | (df["Age"] > 120)).sum())
df["Age Group"] = pd.cut(df["Age"], bins=[-1, 17, 34, 49, 64, 120],
                         labels=["0-17", "18-34", "35-49", "50-64", "65+"])
df["Admission Month"] = df["Date of Admission"].dt.to_period("M").astype(str)
df["Admission Year"] = df["Date of Admission"].dt.year

# 7. Data minimization: drop columns we do not need
df = df.drop(columns=["Name", "Room Number"])

# 8. Final report and save
report["rows_clean"] = len(df)
report["billing_missing_after"] = int(df["Billing Amount"].isna().sum())
report["length_of_stay_min"] = int(df["Length of Stay"].min())
report["length_of_stay_median"] = float(df["Length of Stay"].median())
report["length_of_stay_max"] = int(df["Length of Stay"].max())
report["age_min"] = int(df["Age"].min())
report["age_max"] = int(df["Age"].max())

df.to_csv(OUT, index=False)
for k, v in report.items():
    print(k, ":", v)