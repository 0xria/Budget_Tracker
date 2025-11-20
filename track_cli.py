class Budget:
    def __init__(self, date, description, amount):
        self.date = date
        self.description = description
        self.amount = amount
      

class BudgetTracker:
    def __init__(self):
        self.budgets = []

    def add_budget(self, budget):
            self.budgets.append(budget)
        
    def remove_budget(self, index):
            if 0 <= index < len(self.budgets):
                del self.budgets[index]
                print("Budget removed successfully.")
            else:
                print("Invalid budget index.")
        
    def see_budgets(self):
            if len(self.budgets) == 0:
                print("No budgets found.")
            else:
                print("Budget List:")
                for i, budget in enumerate(self.budgets, start=1):
                    print(f"{1}. Date: {budget.date}, Description: {budget.description}, Amount: {budget.amount:.2f}")

    def total_budgets(self):
            total = sum(budget.amount for budget in self.budgets)
            print(f"Total Budgets: £{total:.2f}")           

def main():
     tracker = BudgetTracker()

     while True:
          print("\nBudget Tracker Menu:")
          print("i. Add Budget")
          print("ii. Remove Budget")
          print("iii. View Budgets")
          print("iv. Total Budgets")
          print("v. Exit")

          choice = input("Make a Pick: 'i-v': ")

          if choice == "i":
               date = input("Enter the date (YYYY-MM-DD):")
               description = input("Enter the description:")
               amount = float(input("Enter the amount: £"))
               budget = Budget(date, description, amount)
               tracker.add_budget(budget)
               print("Budget added successfully.")
          elif choice == "ii":
               index = int(input("Enter the budget index to delete:")) - 1
               tracker.remove_budget(index)
          elif choice == "iii":
               tracker.see_budgets()
          elif choice == "iv":
               tracker.total_budgets()
          elif choice == "v":
               print("Exiting Budget Tracker. Goodbye!")
               break
          else:
               print("Invalid pick. Please try again.")

if __name__ == "__main__":
    main()