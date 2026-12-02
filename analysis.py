import sqlite3
import pandas as pd

df = pd.read_csv("data/cleaned_healthcare.csv")
conn = sqlite3.connect("data/healthcare.db")
df.to_sql("patients", conn, if_exists="replace", index=False)

queries = {
    "Average billing by condition": """
        SELECT "Medical Condition" AS condition,
               ROUND(AVG("Billing Amount"), 2) AS avg_billing,
               COUNT(*) AS admissions
        FROM patients GROUP BY condition ORDER BY avg_billing DESC;""",

    "Average billing by admission type": """
        SELECT "Admission Type" AS admission_type,
               ROUND(AVG("Billing Amount"), 2) AS avg_billing,
               COUNT(*) AS admissions
        FROM patients GROUP BY admission_type ORDER BY avg_billing DESC;""",

    "Total billing by insurance provider": """
        SELECT "Insurance Provider" AS insurance,
               ROUND(SUM("Billing Amount"), 0) AS total_billing,
               ROUND(100.0 * SUM("Billing Amount") /
                     (SELECT SUM("Billing Amount") FROM patients), 1) AS pct_of_total
        FROM patients GROUP BY insurance ORDER BY total_billing DESC;""",

    "Average length of stay by condition": """
        SELECT "Medical Condition" AS condition,
               ROUND(AVG("Length of Stay"), 2) AS avg_days
        FROM patients GROUP BY condition ORDER BY avg_days DESC;""",

    "Average length of stay by admission type": """
        SELECT "Admission Type" AS admission_type,
               ROUND(AVG("Length of Stay"), 2) AS avg_days
        FROM patients GROUP BY admission_type ORDER BY avg_days DESC;""",

    "Admissions by month": """
        SELECT "Admission Month" AS month, COUNT(*) AS admissions
        FROM patients GROUP BY month ORDER BY month;""",

    "Age groups": """
        SELECT "Age Group" AS age_group, COUNT(*) AS patients,
               ROUND(AVG("Billing Amount"), 2) AS avg_billing
        FROM patients GROUP BY age_group ORDER BY age_group;""",
}

for name, q in queries.items():
    result = pd.read_sql_query(q, conn)
    print("\n==", name, "==")
    if len(result) > 12:
        print(result.head(3).to_string(index=False))
        print("...")
        print(result.tail(3).to_string(index=False))
    else:
        print(result.to_string(index=False))

conn.close()