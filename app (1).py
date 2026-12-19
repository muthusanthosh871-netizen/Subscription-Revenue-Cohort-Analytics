
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Subscription Revenue Dashboard",
    layout="wide"
)

df = pd.read_csv("subscription_revenue_cleaned.csv")
df['signup_date'] = pd.to_datetime(df['signup_date'])

st.title("Subscription Revenue & Cohort Analytics Dashboard")
st.write("Revenue Analysis and Customer Retention")

# Customer Details
st.subheader("Subscription Customer Details")
st.dataframe(df, use_container_width=True)

# KPI Metrics
st.subheader("Business Performance")

col1, col2, col3, col4 = st.columns(4)

total_revenue = df['Monthly_Revenue'].sum()
total_customers = df['Customer_ID'].nunique()

active_customers = df[
    df['payment_status'] == 'Active'
]['Customer_ID'].nunique()

churn_rate = (
    len(df[df['payment_status'] == 'Cancelled'])
    / len(df)
) * 100

col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col2.metric("Total Customers", total_customers)
col3.metric("Active Customers", active_customers)
col4.metric("Churn Rate", f"{churn_rate:.1f}%")

# Monthly Revenue
st.subheader("Monthly Revenue Trend")

monthly_revenue = df.groupby(
    df['signup_date'].dt.to_period('M')
)['Monthly_Revenue'].sum()

fig, ax = plt.subplots()
monthly_revenue.plot(kind='line', marker='o', ax=ax)
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
st.pyplot(fig)

# Revenue by Plan
st.subheader("Revenue by Subscription Plan")

plan_revenue = df.groupby(
    'Subscription_Plan'
)['Monthly_Revenue'].sum()

fig, ax = plt.subplots()
plan_revenue.plot(kind='bar', ax=ax)
ax.set_ylabel("Revenue")
st.pyplot(fig)

# Customer Churn
st.subheader("Customer Churn Analysis")

customer_status = df['payment_status'].value_counts()

fig, ax = plt.subplots()
customer_status.plot(kind='bar', ax=ax)
ax.set_ylabel("Customers")
st.pyplot(fig)

# Revenue by Channel
st.subheader("Revenue by Acquisition Channel")

channel_revenue = df.groupby(
    'acquisition_channel'
)['Monthly_Revenue'].sum()

fig, ax = plt.subplots()
channel_revenue.plot(kind='bar', ax=ax)
ax.set_ylabel("Revenue")
st.pyplot(fig)

# Cohort Analysis
st.subheader("Customer Signup Cohort")

cohort_data = df.groupby(
    df['signup_date'].dt.to_period('M')
)['Customer_ID'].nunique()

st.bar_chart(cohort_data)
