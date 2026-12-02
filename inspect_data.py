import pandas as pd

df = pd.read_csv("data/healthcare_dataset.csv")

print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print("duplicate rows:", df.duplicated().sum())

for col in ["Gender", "Blood Type", "Medical Condition", "Insurance Provider",
            "Admission Type", "Medication", "Test Results"]:
    print("\n", col)
    print(df[col].value_counts(dropna=False))

print("\nBilling Amount")
print(df["Billing Amount"].describe())
print("negative billing:", (df["Billing Amount"] < 0).sum())

adm = pd.to_datetime(df["Date of Admission"], errors="coerce")
dis = pd.to_datetime(df["Discharge Date"], errors="coerce")
print("admission range:", adm.min(), "to", adm.max())
print("discharge before admission:", (dis < adm).sum())