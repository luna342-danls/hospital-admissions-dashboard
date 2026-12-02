# Hospital Admissions Dashboard

An interactive dashboard built with Python, SQL and Streamlit on a synthetic
healthcare dataset (55,500 admission records, 2019-2024).

**Dataset:** [Healthcare Dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset)
on Kaggle (synthetic, not included in this repo).

![Dashboard](screenshots/dashboard.png)

## Questions answered
1. How does billing differ by medical condition and admission type?
2. Which insurance providers account for the most billing?
3. How long do patients stay, by condition and admission type?
4. How do admissions change over time?
5. What does the age distribution look like?

## Tools
Python (Pandas, Plotly), SQL (SQLite), Streamlit

## Data cleaning
| Check | Result |
|---|---|
| Missing values | 0 |
| Duplicate rows (all columns identical) | 534 removed |
| Negative billing amounts | 106 set to missing (kept the rows) |
| Discharge before admission | 0 |
| Invalid dates or ages | 0 |
| Rows after cleaning | 54,966 |

Decisions:
- Negative bills were set to missing instead of corrected, because it is impossible
  to know whether they were refunds or errors. Taking the absolute value would
  have invented data.
- Name and Room Number were dropped. They are not needed for the analysis
  (data minimization, as with real patient data).
- New fields: Length of Stay (1 to 30 days, median 15), Age Group, Admission Month.

## Findings
Billing, length of stay and insurance mix are almost uniform across conditions and
admission types, for example every insurer accounts for about 20% of total billing.
This is typical of synthetic data. The value of this project is the cleaning
pipeline, the SQL analysis and the interactive dashboard, not the findings.

## Limitations
- The data is artificially generated, so patterns are not real healthcare insights.
- Data runs from 8 May 2019 to 7 May 2024, so the first and last months are partial.
- The 0-17 age group only contains ages 13-17 (116 patients), too few to compare.
- Billing averages exclude the 106 invalid negative amounts.

## How to run
```bash
pip install -r requirements.txt
# download the dataset from Kaggle into data/healthcare_dataset.csv
python clean_data.py
python analysis.py
streamlit run app.py
```