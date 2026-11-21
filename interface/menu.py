class Menu:
    def __init__(self):
        pass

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

    def run(self):    
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "0":
                print("Thank you for using Student Expense and Budget Tracker!")
                break

            elif choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
                print("This feature is under development.")

            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    menu = Menu()
    menu.run()