import argparse
import calendar
from rich.table import Table
from rich.console import Console
from db.expenses import add_expense, read_expenses, summary_of_expenses, delete_expense, summary_of_month

parser = argparse.ArgumentParser(prog="expense-tracker")

subparsers = parser.add_subparsers(dest="command")

add_parser = subparsers.add_parser("add", help="Add a new expense")
add_parser.add_argument("--description", help="expense description",)
add_parser.add_argument("--amount", type=int, help="amount spent",)

list_parser = subparsers.add_parser("list", help="list all expenses")

summary_parser = subparsers.add_parser("summary", help="summary of the expenses")
summary_parser.add_argument("--month", type=int, help="summary of the month",)

delete_parser = subparsers.add_parser("delete",  help="delete an expense")
delete_parser.add_argument("--id",type=int, help="Id of the expense to be deleted")

args = parser.parse_args()

def print_expenses(expenses):
    console = Console()
    table = Table(title="Expense Manager")
    table.add_column('Id')
    table.add_column('Date')
    table.add_column('Description')
    table.add_column("Amount")

    for expense in expenses:
        id_, date_, desc, amount = expense  
        table.add_row(str(id_), date_.strftime("%Y-%m-%d %H:%M"), desc, str(amount))

    console.print(table)

if args.command == "add":
    expense_id = add_expense(args.description, args.amount)
    
    print(f"Expense added successfully (ID: {expense_id})")
   
elif args.command == "list":
    expenses = read_expenses()
    print_expenses(expenses)

elif args.command == "summary":
    if args.month is None:
        total_expenses = summary_of_expenses()
        print(f"Total expenses: ₹{float(total_expenses):,.2f}")
    else:
        month_expense = summary_of_month(args.month)
        month_name = calendar.month_name[args.month]
        print(f"Total summary for {month_name} month : ${month_expense}")

elif args.command == "delete":
    delete = delete_expense(args.id)
    print("Expenses deleted sucessfully")
