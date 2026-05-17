import streamlit as st
import pandas as pd
import plotly.express as px
from utils.security_rules import rule_based_security
from alerts.email_alert import get_new_internships, send_email

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(
    page_title="Internship Tracker",
    
    layout="wide"
)

st.title("Internship Opportunity Tracker")

# =============================
# LOAD DATA
# =============================
try:
    df = pd.read_csv("data/internships.csv")
except FileNotFoundError:
    st.error("internships.csv not found. Run scraper first.")
    st.stop()

df = df.fillna("")

# Required columns check
required_columns = ["title", "company", "paid", "link", "source", "domain"]
missing_cols = [c for c in required_columns if c not in df.columns]

if missing_cols:
    st.error(f" Missing columns in internships.csv: {missing_cols}")
    st.stop()

# =============================
# SECURITY CLASSIFICATION
# =============================
df["Security"] = df.apply(rule_based_security, axis=1)

# =============================
# SIDEBAR FILTERS
# =============================
st.sidebar.header("Filters")

domain_filter = st.sidebar.multiselect(
    "Select Domain",
    sorted(df["domain"].unique())
)

platform_filter = st.sidebar.multiselect(
    "Select Platform",
    sorted(df["source"].unique())
)

paid_filter = st.sidebar.selectbox(
    "Paid / Unpaid",
    ["All", "Paid", "Unpaid"]
)

security_filter = st.sidebar.multiselect(
    "Security Status",
    sorted(df["Security"].unique()),
    default=sorted(df["Security"].unique())
)

# Apply filters
filtered_df = df.copy()

if domain_filter:
    filtered_df = filtered_df[filtered_df["domain"].isin(domain_filter)]

if platform_filter:
    filtered_df = filtered_df[filtered_df["source"].isin(platform_filter)]

if paid_filter != "All":
    filtered_df = filtered_df[filtered_df["paid"] == paid_filter]

if security_filter:
    filtered_df = filtered_df[filtered_df["Security"].isin(security_filter)]

# =============================
# MAIN TABLE
# =============================
st.subheader("Internship Listings")
st.dataframe(filtered_df, use_container_width=True)

# =============================
# NOTIFICATION BUTTON
# =============================
if st.button("Notify New Internships"):
    new_jobs = get_new_internships(filtered_df)
    send_email(new_jobs)
    st.success("Notification processed (Demo Mode)")

# =============================
# VISUAL ANALYTICS
# =============================
st.divider()
st.header("Internship Insights")

col1, col2 = st.columns(2)

# Domain-wise chart
with col1:
    domain_df = filtered_df["domain"].value_counts().reset_index()
    domain_df.columns = ["Domain", "Internships"]

    fig_domain = px.bar(
        domain_df,
        x="Domain",
        y="Internships",
        color="Domain",
        text="Internships",
        title="Internships by Domain"
    )
    fig_domain.update_layout(showlegend=False)
    st.plotly_chart(fig_domain, use_container_width=True)

# Platform-wise chart
with col2:
    platform_df = filtered_df["source"].value_counts().reset_index()
    platform_df.columns = ["Platform", "Internships"]

    fig_platform = px.pie(
        platform_df,
        names="Platform",
        values="Internships",
        hole=0.45,
        title="Internships by Platform"
    )
    st.plotly_chart(fig_platform, use_container_width=True)

col3, col4 = st.columns(2)

# Paid vs Unpaid chart
with col3:
    paid_df = filtered_df["paid"].value_counts().reset_index()
    paid_df.columns = ["Type", "Count"]

    fig_paid = px.bar(
        paid_df,
        x="Type",
        y="Count",
        color="Type",
        text="Count",
        title="Paid vs Unpaid Internships"
    )
    st.plotly_chart(fig_paid, use_container_width=True)

# Security status chart
with col4:
    security_df = filtered_df["Security"].value_counts().reset_index()
    security_df.columns = ["Security Status", "Count"]

    fig_security = px.pie(
        security_df,
        names="Security Status",
        values="Count",
        hole=0.4,
        title="Internship Security Classification"
    )
    st.plotly_chart(fig_security, use_container_width=True)

# =============================
# FOOTER
# =============================


