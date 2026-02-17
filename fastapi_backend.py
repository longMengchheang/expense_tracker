from fastapi import FastAPI, HTTPException
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

DB_CONFIG = {
    "dbname": "expense_tracker",
    "user": "postgres",
    "password": "Admin123",
    "host": "localhost",
    "port": "5432"
}

def get_connection():
    return psycopg2.connect(cursor_factory=RealDictCursor, **DB_CONFIG)


@app.get("/")
def root():
    return {"message": "Expense Tracker API Running"}

# Add Expense
@app.post("/expenses")
def add_expense(category: str, amount: float):
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        """
        INSERT INTO expenses (category, amount)
        VALUES (%s, %s)
        RETURNING id, category, amount, created_at;
        """,
        (category, amount)
    )

    new_expense = cur.fetchone()
    con.commit()
    cur.close()
    con.close()

    return new_expense

# View All Expenses
@app.get("/expenses")
def get_expenses():
    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM expenses;")
    expenses = cur.fetchall()

    cur.close()
    con.close()
    return expenses

# View Expense by ID 
@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "SELECT * FROM expenses WHERE id = %s;",
        (expense_id,)
    )

    expense = cur.fetchone()
    cur.close()
    con.close()

    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")

    return expense

#  Delete Expense 
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "SELECT * FROM expenses WHERE id = %s;",
        (expense_id,)
    )
    expense = cur.fetchone()

    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")

    cur.execute(
        "DELETE FROM expenses WHERE id = %s;",
        (expense_id,)
    )

    con.commit()
    cur.close()
    con.close()

    return expense
