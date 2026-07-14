import pandas as pd
import psycopg2
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Real-Time Sales Analytics")


@st.cache_data(ttl=30)
def load_data():
    conn = psycopg2.connect(host="postgres", dbname="salesdb", user="sales", password="sales")
    df = pd.read_sql("select * from analytics.daily_sales_summary order by order_date desc", conn)
    conn.close()
    return df


df = load_data()

if df.empty:
    st.info("No data yet. Wait for the Airflow DAG to run once, then refresh.")
else:
    col1, col2, col3 = st.columns(3)
    col1.metric("Total revenue", f"${df['total_revenue'].sum():,.2f}")
    col2.metric("Total orders", int(df["num_orders"].sum()))
    col3.metric("Products sold", int(df["units_sold"].sum()))

    st.subheader("Revenue by day")
    daily = df.groupby("order_date")["total_revenue"].sum().reset_index()
    st.bar_chart(daily.set_index("order_date"))

    st.subheader("Top products")
    top = df.groupby("product_name")["total_revenue"].sum().sort_values(ascending=False)
    st.bar_chart(top)

    st.subheader("Raw data")
    st.dataframe(df)
