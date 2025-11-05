from fastapi import FastAPI, Request
import db_helper
import logging

app = FastAPI()
logger = logging.getLogger("main")

# ---------- 1️⃣ FETCH EXPENSES ----------
@app.get("/expenses/{expense_date}")
def get_expenses(expense_date: str):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    return {"data": expenses}


# ---------- 2️⃣ SAVE / UPDATE EXPENSES ----------
@app.post("/expenses/{expense_date}")
async def save_expenses(expense_date: str, request: Request):
    expenses = await request.json()

    # delete existing expenses for that date
    db_helper.delete_expenses_for_date(expense_date)

    # insert the new list
    for exp in expenses:
        db_helper.insert_expense(
            expense_date,
            exp.get("amount", 0),
            exp.get("category", ""),
            exp.get("notes", "")
        )

    logger.info(f"Updated {len(expenses)} expenses for {expense_date}")
    return {"message": "Expenses updated successfully"}


# ---------- 3️⃣ ANALYTICS ----------
@app.post("/analytics/")
async def get_analytics(request: Request):
    body = await request.json()
    start_date = body.get("start_date")
    end_date = body.get("end_date")

    summary = db_helper.get_expense_summary(start_date, end_date)

    total_amount = sum(item["total"] for item in summary)
    analytics_data = {}

    for item in summary:
        category = item["category"]
        total = float(item["total"])
        percentage = (total / total_amount * 100) if total_amount > 0 else 0
        analytics_data[category] = {
            "total": total,
            "percentage": percentage
        }

    return analytics_data
