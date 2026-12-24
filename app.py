import streamlit as st
import pandas as pd
st.set_page_config(page_title="UrbanPulse NYC 311 Dashboard", layout="wide")
st.title('UrbanPulse NYC - 311 Service Requests')
st.write("Interactive overview of cleaned NYC 311 service request data.")
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_NYC_311.csv")
df = load_data()
if "agency" in df.columns:
    agencies = ["All"] + sorted(df["agency"].unique().tolist())
    selected_agency = st.sidebar.selectbox("Select Agency", agencies)
if selected_agency != "All":
    df = df[df["agency"] == selected_agency]
if "borough" in df.columns:
    boroughs = ["All"] + sorted(df["borough"].unique().tolist())
    selected_borough = st.sidebar.selectbox("Select Borough", boroughs)
if selected_borough != "All":
  df = df[df["borough"] == selected_borough]
col1, col2, col3 =st.columns(3)
col1.metric("Totsal Complaints", f"{len(df):,}") 
if "complaint_type" in df.columns:
    col2.metric("Unique Complaint Types", df["complaint_type"].nunique())
if "agency" in df.columns:
    col3.metric("Active Agency", df["agency"].nunique())
    st.divider()
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        if "complaint_type" in df.columns:
            st.subheader("Complaints by Agency")
            st.bar_chart(df["agency"].value_counts().head(10))

    st.subheader("Filltered Data Preview")
    st.dataframe(df.head(50), use_container_width=True)
if "created_date" in df.columns:
    st.subheader("Complaints Over Time")
    df['date_only'] = pd.to_datetime(df["created_date"], errors="coerce").dt.date
    daily_counts = df["date_only"].value_counts().sort_index()
    st.line_chart(daily_counts)


    
    


                
                
