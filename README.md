# Expense Tracker CLI

A command-line Expense Tracker built with **Python and PostgreSQL** to manage daily expenses directly from the terminal.

This project was built while learning Python backend development, database integration, SQL, and command-line application development.

## Features

- Add a new expense with a description and amount
- View all recorded expenses
- View the total amount spent
- View expenses for a specific month
- Delete an expense by ID
- Store expense data persistently in PostgreSQL
- Display expenses in a formatted terminal table using Rich

## Tech Stack

- **Python**
- **PostgreSQL**
- **psycopg2** – PostgreSQL database connection
- **Rich** – formatted terminal output
- **argparse** – command-line argument parsing
- **python-dotenv** – environment variable management

## Project Structure

```text
expense-tracker-cli/
│
├── db/
│   ├── connection.py      # PostgreSQL database connection
│   └── expenses.py        # Database operations for expenses
│
├── tests/
│   └── test_expenses.py   # Tests
│
├── .env.example           # Environment variable template
├── .gitignore
├── config.py              # Database configuration
├── main.py                # CLI entry point
└── requirements.txt       # Python dependencies
```

## Prerequisites

Before running the application, make sure you have:

- Python 3 installed
- PostgreSQL installed and running
- A PostgreSQL database created for the application

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/preethiangelin1/expense-tracker-cli.git
cd expense-tracker-cli
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a `.env` file in the project root based on `.env.example`:

```env
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

> Never commit your actual `.env` file or database credentials to GitHub.

## Database Setup

Create a PostgreSQL database and an `expenses` table.

Example:

```sql
CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    description TEXT NOT NULL,
    amount NUMERIC NOT NULL
);
```

## Usage

The application is run through `main.py`.

### Add an expense

```bash
python3 main.py add --description "Lunch" --amount 250
```

Example output:

```text
Expense added successfully (ID: 1)
```

### List expenses

```bash
python3 main.py list
```

The expenses are displayed in a formatted table containing:

- ID
- Date
- Description
- Amount

### View total expenses

```bash
python3 main.py summary
```

Example:

```text
Total expenses: ₹1,250.00
```

### View expenses for a specific month

```bash
python3 main.py summary --month 8
```

The month is specified using its numerical value:

```text
1  → January
2  → February
...
8  → August
...
12 → December
```

### Delete an expense

```bash
python3 main.py delete --id 1
```

## What I Learned

Building this project helped me practice:

- Python functions and modules
- `argparse` for building CLI applications
- PostgreSQL and SQL queries
- Connecting Python applications to PostgreSQL
- CRUD operations
- Environment variables and configuration
- Separating database logic from application logic
- Using Rich to improve terminal output
- Basic project structure and dependency management

## Future Improvements

Some improvements that could be added in future versions:

- Add expense categories
- Add date-based filtering
- Improve input validation
- Add update/edit expense functionality
- Add more comprehensive automated tests
- Improve error handling for database connection failures
- Add monthly and category-wise reports

## License

This project is for learning and portfolio purposes.
