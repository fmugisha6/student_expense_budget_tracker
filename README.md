# Student Expense and Budget Tracker

## Description
The **Student Expense and Budget Tracker** is a Python command-line application that helps students manage their personal finances. Students can record money they receive, log and categorize expenses, create budgets for specific date periods, monitor their spending against limits, and save or review historical budget snapshots.

All financial records are stored in a shared, cloud-hosted **MySQL database on Aiven**, enabling seamless collaboration and testing across the development team.

---

## Problem Statement
Many students receive funds from parents, scholarships, part-time jobs, or other sources, yet struggle to track how much money comes in, where it is spent, and how much remains. Without a structured and accessible way to monitor spending against a plan, students risk overspending and running out of limited resources. This application solves that problem by providing an intuitive CLI tool to record transactions, enforce spending limits, and analyze financial activity.

---

## Project Objectives
1. Help students record incoming funds (income).
2. Help students record and categorize outgoing funds (expenses).
3. Allow students to create budgets for specific time periods.
4. Automatically calculate total income, total expenses, remaining cash, and remaining budget.
5. Enable students to monitor spending by category against their planned budget.
6. Allow students to save and review previous budget summaries.
7. Persist all financial records reliably in a hosted MySQL database.

---

## Features
* **Add Income & Expenses:** Record financial transactions with amount (RWF), category, description, and date.
* **Manage Transactions:** View all recorded transactions, edit existing entries, or delete records.
* **Create Budgets:** Define budget periods with a name, start date, end date, planned income, and spending limit.
* **Budget Summary Calculations:** View real-time calculations of total income, total expenses, remaining cash, and remaining budget for a selected period.
* **Spending by Category:** Group and rank expenses by category within a budget's date range.
* **Budget History Snapshots:** Save point-in-time summaries to history and view past snapshots (with automatic cascading deletion when a parent budget is removed).
* **Input Validation & Error Handling:** Reject invalid amounts, dates, or empty fields gracefully without crashing.

---

## Technologies Used
* **Language:** Python 3.10+
* **Database:** MySQL (hosted on **Aiven**)
* **Database Connector:** `mysql-connector-python`
* **Environment Management:** `python-dotenv`
* **Testing:** Python built-in `unittest` framework
* **Version Control & Collaboration:** Git & GitHub

---

## Repository Structure

```text
student-expense-budget-tracker/
├── main.py                     # Application entry point
├── README.md                   # Project documentation and setup guide
├── requirements.txt            # Required Python packages
├── .gitignore                  # Excludes secrets, virtual environments, and cache files
├── .env.example                # Template for required environment variables
├── database/
│   ├── __init__.py
│   ├── db_connection.py        # Manages TLS/SSL connection to Aiven MySQL
│   ├── schema.sql              # SQL definitions for transactions, budgets, and budget_history
│   └── setup_database.py       # Script to initialize database tables
├── models/
│   ├── __init__.py
│   ├── transaction.py          # Transaction data model
│   ├── budget.py               # Budget data model
│   └── budget_history.py       # BudgetHistory snapshot data model
├── services/
│   ├── __init__.py
│   ├── transaction_service.py  # CRUD operations for transactions
│   ├── budget_service.py       # Budget creation and summary calculations
│   └── report_service.py       # Category spending reports and budget history persistence
├── interface/
│   ├── __init__.py
│   └── menu.py                 # Command-line interface and user interaction
├── utils/
│   ├── __init__.py
│   └── validators.py           # Reusable input validation functions
├── tests/
│   ├── __init__.py
│   └── test_validators.py      # Automated unit tests for validators
└── screenshots/                # Application screenshots for documentation
```

---

## Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<REPOSITORY-OWNER>/student-expense-budget-tracker.git
   cd student-expense-budget-tracker
   ```

2. **Create and activate a virtual environment:**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Database Configuration

This project connects to a shared **Aiven MySQL** instance using TLS/SSL verification. Never commit your `.env` file or CA certificate to GitHub.

1. **Create a local `.env` file** in the project root by copying `.env.example`:
   ```bash
   cp .env.example .env
   ```

2. **Populate `.env`** with the shared Aiven connection details provided by the Database Lead:
   ```env
   DB_HOST=your_aiven_host
   DB_PORT=your_aiven_port
   DB_NAME=your_database_name
   DB_USER=your_shared_application_user
   DB_PASSWORD=your_database_password
   DB_SSL_CA=certs/ca.pem
   ```

3. **Add the CA Certificate:**
   Create a `certs/` folder in the project root and save the Aiven CA certificate file as `certs/ca.pem`.

4. **Initialize the Database Tables** *(run once by the Database Lead if tables do not yet exist)*:
   ```bash
   python -m database.setup_database
   ```

---

## How to Run the Application

From the project root directory (with your virtual environment activated), run:

```bash
python main.py
```

### Running Automated Tests
To execute the unit test suite:

```bash
python -m unittest discover -s tests
```

---

## Team Members & Responsibilities

| Member | Role | Feature Branch | Assigned Files |
| :--- | :--- | :--- | :--- |
| **Frank** | Database & Integration Lead | `feature/database-integration` | `main.py`, `database/db_connection.py`, `database/schema.sql`, `database/setup_database.py`, `.env.example`, `.gitignore` |
| **Mucyo** | Transaction Management | `feature/transactions` | `models/transaction.py`, `services/transaction_service.py` |
| **Sacha** | Budget Management & Calculations | `feature/budgets` | `models/budget.py`, `services/budget_service.py` |
| **Steve** | Command-Line Interface (CLI) | `feature/cli-menu` | `interface/menu.py` |
| **Bruno** | Reports & Budget History | `feature/reports-history` | `models/budget_history.py`, `services/report_service.py` |
| **Janson** | Validation & Testing | `feature/validation-tests` | `utils/validators.py`, `tests/test_validators.py` |

---

## Known Limitations
* **Shared Prototype Database:** The application does not include user registration, login authentication, or individual `user_id` ownership. All records in the shared Aiven database are visible to anyone running the application.
* **Date-Based Budget Grouping:** Transactions are linked to a budget summary strictly by checking whether `transaction_date` falls between the budget's `start_date` and `end_date`, rather than via a direct foreign key.
* **Static History Snapshots:** Saved budget history records capture financial totals at the moment they are saved and do not automatically recalculate if underlying transactions are edited or deleted afterward.
* **CLI Interface Only:** The prototype operates solely via the terminal and does not include a web interface, mobile app, or external banking/mobile-money integrations.
