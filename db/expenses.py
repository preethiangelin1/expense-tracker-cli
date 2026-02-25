from db.connection import get_connection

def add_expense(description, amount):
    # get database connection
    conn = get_connection()
    # get cursor object
    cur = conn.cursor()
    # execute insert query
    cur.execute(
        """
            INSERT INTO expenses (description, amount)
            VALUES (%s, %s)
            RETURNING id;
        """,
        (description, amount)
    )
    # commit
    expense_id = cur.fetchone()[0]
    conn.commit()
    # close connection
    cur.close()
    conn.close()

    return expense_id

def read_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return rows

def summary_of_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT SUM(amount) FROM expenses")
    sum = cur.fetchone()[0]
    cur.close()
    conn.close()

    return sum

def delete_expense(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = %s",(id,))
    conn.commit()
    cur.close()
    conn.close()

def summary_of_month(month):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
            """
                SELECT SUM(amount)
                FROM expenses
                WHERE EXTRACT(MONTH FROM date) = %s
            """,
            (month,)
    )
    sum = cur.fetchone()[0]
    cur.close()
    conn.close()

    return sum








