from models.transaction import Transaction
from services.transaction_service import TransactionService
from models.budget import Budget
from services.budget_service import BudgetService 
from services.report_service import ReportService
from utils.validators import (
    validate_amount,
    validate_text,
    validate_date,
    validate_positive_integer
)
class Menu:
    def __init__(self):
        self.transaction_service = TransactionService()
        self.budget_service = BudgetService() 
        self.report_service = ReportService()
    
    def display_menu(self):
        print("\n======================================")
        print(" STUDENT EXPENSE AND BUDGET TRACKER")
        print("======================================")
        print("1. Add income")
        print("2. Add expense")
        print("3. View all transactions")
        print("4. Edit transaction")
        print("5. Delete transaction")
        print("6. Create budget")
        print("7. View budget summary")
        print("8. View spending by category")
        print("9. Save budget summary to history")
        print("10. View budget history")
        print("0. Exit")
        print("======================================")

    def _record_transaction(self, transaction_type):
        try:
            amount = validate_amount(input("Enter amount: "))
            category = validate_text(input("Enter category: "), "Category")
            description = validate_text(input("Enter description: "), "Description")
            transaction_date = validate_date(input("Enter date (YYYY-MM-DD): "))

            transaction = Transaction(
                transaction_type=transaction_type,
                amount=amount,
                category=category,
                description=description,
                transaction_date=transaction_date
            )

            transaction_id = self.transaction_service.add_transaction(transaction)
            print(f"Transaction added successfully! ID: {transaction_id}")

        except Exception as error:
            print(f"Error: {error}")

    def _view_transactions(self):
        try:
            transactions = self.transaction_service.get_all_transactions()

            if not transactions:
                print("No transactions found.")
                return

            print("\n===== ALL TRANSACTIONS =====")

            for transaction in transactions:
                print(f"ID: {transaction['id']}")
                print(f"Type: {transaction['transaction_type']}")
                print(f"Amount: {transaction['amount']}")
                print(f"Category: {transaction['category']}")
                print(f"Description: {transaction['description']}")
                print(f"Date: {transaction['transaction_date']}")
                print("----------------------------")

        except Exception as error:
            print(f"Error: {error}")

    def _edit_transaction(self):
        try:
            transaction_id = validate_positive_integer(
                input("Enter transaction ID to edit: ")
            )

            transaction_type = validate_text(
                input("Enter new type (income/expense): "),
                "Transaction type"
            )

            if transaction_type not in ["income", "expense"]:
                print("Invalid transaction type!")
                return

            amount = validate_amount(input("Enter new amount: "))
            category = validate_text(input("Enter new category: "), "Category")
            description = validate_text(input("Enter new description: "), "Description")
            transaction_date = validate_date(input("Enter new date (YYYY-MM-DD): "))

            transaction = Transaction(
                id=transaction_id,
                transaction_type=transaction_type,
                amount=amount,
                category=category,
                description=description,
                transaction_date=transaction_date
            )

            self.transaction_service.update_transaction(transaction)
            print("Transaction updated successfully!")

        except Exception as error:
            print(f"Error: {error}")

        
        
     
    def _delete_transaction(self):   
        try:
            transaction_id = validate_positive_integer(
                input("Enter transaction ID to delete: ")
            )

            self.transaction_service.delete_transaction(transaction_id)
            print("Transaction deleted successfully!")

        except Exception as error:
            print(f"Error: {error}") 

    
    def _create_budget(self):
        try:
            period_name = validate_text(
                input("Enter budget period name: "),
                "Period name"
            )

            start_date = validate_date(
                input("Enter start date (YYYY-MM-DD): ")
            )

            end_date = validate_date(
                input("Enter end date (YYYY-MM-DD): ")
            )

            planned_income = validate_amount(
                input("Enter planned income: ")
            )

            spending_limit = validate_amount(
                input("Enter spending limit: ")
            )

            budget = Budget(
                period_name=period_name,
                start_date=start_date,
                end_date=end_date,
                planned_income=planned_income,
                spending_limit=spending_limit
            )

            budget_id = self.budget_service.create_budget(budget)
            print(f"Budget created successfully! ID: {budget_id}")

        except Exception as error:
            print(f"Error: {error}")

            
    def _view_budget_summary(self):
        try:
            budgets = self.budget_service.get_all_budgets()

            if not budgets:
                print("No budgets found.")
                return

            print("\n===== AVAILABLE BUDGETS =====")

            for budget in budgets:
                print(
                    f"ID: {budget['id']} | "
                    f"Name: {budget['period_name']} | "
                    f"Start: {budget['start_date']} | "
                    f"End: {budget['end_date']}"
                )

            budget_id = validate_positive_integer(
                input("Enter budget ID to view summary: ")
            )

            summary = self.budget_service.get_budget_summary(budget_id)

            if not summary:
                print("Budget not found.")
                return

            print("\n===== BUDGET SUMMARY =====")
            print(f"Budget ID: {summary['budget_id']}")
            print(f"Period: {summary['period_name']}")
            print(f"Start date: {summary['start_date']}")
            print(f"End date: {summary['end_date']}")
            print(f"Planned income: {summary['planned_income']}")
            print(f"Spending limit: {summary['spending_limit']}")
            print(f"Total income: {summary['total_income']}")
            print(f"Total expenses: {summary['total_expenses']}")
            print(f"Remaining cash: {summary['remaining_cash']}")
            print(f"Remaining budget: {summary['remaining_budget']}")

        except Exception as error:
            print(f"Error: {error}")
    
    def _view_spending_by_category(self):
             print("\n===== SPENDING BY CATEGORY =====")

        try:
            budgets = self.budget_service.get_all_budgets()

            if not budgets:
                print("No budgets found.")
                return

            for budget in budgets:
                print(
                    f"ID: {budget['id']} | "
                    f"Name: {budget['period_name']}"
                )

            budget_id = validate_positive_integer(
                input("Enter budget ID: ")
            )

            spending = self.report_service.get_spending_by_category(budget_id)

            if spending is None:
                print("Budget not found.")
                return

            if not spending:
                print("No expenses found for this budget.")
                return

            for item in spending:
                print(f"{item['category']}: {item['total_spent']:.2f}")

        except Exception as error:
                print(f"Error: {error}")
    def run(self):

        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self._record_transaction("income")

            elif choice == "2":
                self._record_transaction("expense")

            elif choice == "3":
                self._view_transactions()

            elif choice == "4":
                self._edit_transaction()  

            elif choice == "5":
                self._delete_transaction()

            elif choice == "6":
                self._create_budget()

            elif choice == "7":
                self._view_budget_summary()

            elif choice == "8":
                self._view_spending_by_category()
            elif choice == "9":
                print("Feature 9 is under development.")
            elif choice == "10":
                print("Feature 10 is under development.") 
            elif choice == "0":
                print("Thank you for using Student Expense and Budget Tracker!")
                break

            else:
                print("Invalid choice! Please try again.")       



if __name__ == "__main__":
    menu = Menu()
    menu.run()

      
