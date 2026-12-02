import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Hospital Admissions Dashboard", layout="wide")

@st.cache_data
def load():
    return pd.read_csv("data/cleaned_healthcare.csv",
                       parse_dates=["Date of Admission", "Discharge Date"])

df = load()

st.title("Hospital Admissions Dashboard")
st.caption("Synthetic dataset from Kaggle. Patterns are weak because the data is "
           "artificially generated.")

# ---- Sidebar filters ----
st.sidebar.header("Filters")
conditions = sorted(df["Medical Condition"].unique())
admission_types = sorted(df["Admission Type"].unique())
insurers = sorted(df["Insurance Provider"].unique())

sel_cond = st.sidebar.multiselect("Medical condition", conditions, default=conditions)
sel_adm = st.sidebar.multiselect("Admission type", admission_types, default=admission_types)
sel_ins = st.sidebar.multiselect("Insurance provider", insurers, default=insurers)

min_d = df["Date of Admission"].min().date()
max_d = df["Date of Admission"].max().date()
dates = st.sidebar.date_input("Admission date range", (min_d, max_d),
                              min_value=min_d, max_value=max_d)

mask = (df["Medical Condition"].isin(sel_cond)
        & df["Admission Type"].isin(sel_adm)
        & df["Insurance Provider"].isin(sel_ins))
if len(dates) == 2:
    mask &= df["Date of Admission"].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))
f = df[mask]

if f.empty:
    st.warning("No admissions match these filters.")
    st.stop()

# ---- KPI row ----
c1, c2, c3, c4 = st.columns(4)
c1.metric("Admissions", f"{len(f):,}")
c2.metric("Average billing", f"${f['Billing Amount'].mean():,.0f}")
c3.metric("Average length of stay", f"{f['Length of Stay'].mean():.1f} days")
c4.metric("Average age", f"{f['Age'].mean():.0f}")

# ---- Charts ----
left, right = st.columns(2)

by_cond = f.groupby("Medical Condition", as_index=False)["Billing Amount"].mean()
fig = px.bar(by_cond.sort_values("Billing Amount"), x="Billing Amount",
             y="Medical Condition", orientation="h",
             title="Average billing by condition")
fig.update_xaxes(range=[0, by_cond["Billing Amount"].max() * 1.1])
left.plotly_chart(fig, use_container_width=True)

by_ins = f.groupby("Insurance Provider", as_index=False)["Billing Amount"].sum()
fig = px.bar(by_ins.sort_values("Billing Amount"), x="Billing Amount",
             y="Insurance Provider", orientation="h",
             title="Total billing by insurance provider")
right.plotly_chart(fig, use_container_width=True)

by_adm = f.groupby("Admission Type", as_index=False)["Length of Stay"].mean()
fig = px.bar(by_adm, x="Admission Type", y="Length of Stay",
             title="Average length of stay (days) by admission type")
fig.update_yaxes(range=[0, by_adm["Length of Stay"].max() * 1.2])
left.plotly_chart(fig, use_container_width=True)

order = ["0-17", "18-34", "35-49", "50-64", "65+"]
ages = f.groupby("Age Group", as_index=False).size().rename(columns={"size": "Patients"})
fig = px.bar(ages, x="Age Group", y="Patients", title="Patients by age group",
             category_orders={"Age Group": order})
right.plotly_chart(fig, use_container_width=True)

by_month = f.groupby("Admission Month", as_index=False).size().rename(columns={"size": "Admissions"})
fig = px.line(by_month.sort_values("Admission Month"), x="Admission Month",
              y="Admissions", markers=True, title="Admissions per month")
fig.update_yaxes(range=[0, by_month["Admissions"].max() * 1.15])
st.plotly_chart(fig, use_container_width=True)
st.caption("The first month (May 2019) and last month (May 2024) are partial: the data "
           "runs from 8 May 2019 to 7 May 2024. 106 negative bills were treated as missing "
           "and are excluded from billing averages.")