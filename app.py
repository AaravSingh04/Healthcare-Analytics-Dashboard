
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Healthcare Analytics Dashboard", layout="wide")

st.markdown("""
<style>
.main {background:#f6f8fc;}
.kpi{background:linear-gradient(135deg,#4f46e5,#06b6d4);padding:15px;border-radius:12px;color:white;text-align:center;}
</style>
""", unsafe_allow_html=True)

st.title("🏥 Healthcare Analytics Dashboard")

uploaded=st.file_uploader("Upload Patient CSV", type="csv")
if uploaded:
    df=pd.read_csv(uploaded)
else:
    df=pd.read_csv("sample_patients.csv")

c1,c2,c3,c4=st.columns(4)
with c1:
    st.markdown(f"<div class='kpi'><h3>{len(df)}</h3><p>Total Patients</p></div>", unsafe_allow_html=True)
with c2:
    st.markdown(f"<div class='kpi'><h3>{df['Disease'].nunique()}</h3><p>Diseases</p></div>", unsafe_allow_html=True)
with c3:
    st.markdown(f"<div class='kpi'><h3>{df['BMI'].mean():.1f}</h3><p>Avg BMI</p></div>", unsafe_allow_html=True)
with c4:
    st.markdown(f"<div class='kpi'><h3>{df['BloodPressure'].mean():.0f}</h3><p>Avg BP</p></div>", unsafe_allow_html=True)

col1,col2=st.columns(2)
with col1:
    st.plotly_chart(px.histogram(df,x="Age",color="Gender",title="Age Distribution"),use_container_width=True)
    st.plotly_chart(px.box(df,x="Gender",y="BMI",color="Gender",title="BMI Analysis"),use_container_width=True)
    st.plotly_chart(px.histogram(df,x="BloodPressure",color="Gender",title="Blood Pressure Analysis"),use_container_width=True)
with col2:
    st.plotly_chart(px.pie(df,names="Disease",title="Disease Distribution"),use_container_width=True)
    st.plotly_chart(px.pie(df,names="Gender",title="Gender Analysis"),use_container_width=True)

st.dataframe(df,use_container_width=True)
