import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"


def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)

        if response.status_code != 200:
            st.error("Failed to fetch analytics data")
            return

        data = response.json()

        # Handle backend returning {"data": [...]} or just [...]
        if isinstance(data, dict) and "data" in data:
            data = data["data"]

        # CASE 1: if data is a list of dicts
        if isinstance(data, list):
            df = pd.DataFrame(data)

        # CASE 2: if data is a dict of dicts
        elif isinstance(data, dict):
            df = pd.DataFrame([
                {"Category": k, "Total": v["total"], "Percentage": v["percentage"]}
                for k, v in data.items()
            ])
        else:
            st.error("Unexpected data format from backend")
            return

        # Sort and display
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown by Category")
        st.bar_chart(
            data=df_sorted.set_index("Category")["Percentage"],
            use_container_width=True
        )

        # Format totals and percentages
        if "Total" in df_sorted.columns:
            df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        if "Percentage" in df_sorted.columns:
            df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

        st.table(df_sorted)
