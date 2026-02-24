import argparse
import uuid
import os
import json
from datetime import datetime
from rich.table import Table
from rich.console import Console


expenses = []
EXPENSE_FILE = "expenses.json"

console = Console()


parser = argparse.ArgumentParser(prog="expense-tracker")

subparsers = parser.add_subparsers(dest="command")

add_parser = subparsers.add_parser("add", help="Add a new expense")
add_parser.add_argument("--description", help="expense description",)
add_parser.add_argument("--amount", type=int, help="amount spent",)

list_parser = subparsers.add_parser("list", help="list all expenses")
# list_parser.add_argument("list", help="all expenses")

delete_parser = subparsers.add_parser("delete",  help="delete an expense")
delete_parser.add_argument("id", help="Id of the expense to be deleted")

args = parser.parse_args()
now = datetime.now().isoformat()

def load_expenses():
    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE) as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(EXPENSE_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def print_expenses(expenses):

    table = Table(title="Expense Manager")
    table.add_column('Id')
    table.add_column('Date')
    table.add_column('Description')
    table.add_column("Amount")

    for expense in expenses:
        table.add_row(expense['id'],expense['date'],expense['description'],str(expense["amount"]))

    console.print(table)

if args.command == "add":
    expenses = load_expenses()

    expense = {
        "id" : str(uuid.uuid4()),
        "date": now,
        "description" : args.description,   
        "amount":args.amount
    }
    expenses.append(expense)

    save_expenses(expenses)

elif args.command == "list":
    expenses = load_expenses()
    print_expenses(expenses)
