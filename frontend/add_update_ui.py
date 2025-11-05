# 📁 add_update_ui.py
import streamlit as st
from datetime import datetime
import requests

API_URL = "http://localhost:8000"

def add_update_tab():
    st.subheader("Add or Update Expenses")

    # Date input
    selected_date = st.date_input("Select Date", datetime(2024, 8, 2))

    # Fetch existing expenses
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        data = response.json()
        existing_expenses = data.get("data", [])
    else:
        st.error("❌ Failed to retrieve expenses")
        existing_expenses = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    # Expense form
    with st.form(key=f"expense_form_{selected_date}"):
        st.write("### Expenses for:", selected_date)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("Category")
        with col3:
            st.subheader("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]['category']
                notes = existing_expenses[i]['notes']
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input("Amount", min_value=0.0, step=1.0, value=float(amount), key=f"amount_{selected_date}_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox("Category", options=categories, index=categories.index(category), key=f"category_{selected_date}_{i}", label_visibility="collapsed")
            with col3:
                notes_input = st.text_input("Notes", value=notes, key=f"notes_{selected_date}_{i}", label_visibility="collapsed")

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })

        col_save, col_delete = st.columns([1, 1])
        with col_save:
            submit_button = st.form_submit_button(label="💾 Save Expenses")
        with col_delete:
            delete_button = st.form_submit_button(label="🗑️ Delete All")

    # Save button logic
    if submit_button:
        filtered_expenses = [exp for exp in expenses if exp["amount"] > 0]
        response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
        if response.status_code == 200:
            st.success("✅ Expenses updated successfully!")
            st.rerun()
        else:
            st.error("❌ Failed to update expenses")

    # Delete button logic
    if delete_button:
        response = requests.delete(f"{API_URL}/expenses/{selected_date}")
        if response.status_code == 200:
            st.success("🗑️ Expenses deleted successfully!")
            st.rerun()
        else:
            st.error("❌ Failed to delete expenses")
