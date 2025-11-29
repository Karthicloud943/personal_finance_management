import json
import os
from datetime import datetime
from collections import defaultdict

class BudgetManager:
    def __init__(self, username):
        self.username = username
        self.budgets_file = 'budgets.json'
        self.transactions_file = 'transactions.json'
        self.budgets = self.load_budgets()
        self.transactions = self.load_transactions()
        
        self.expense_categories = [
            'Food', 'Rent', 'Transportation', 'Utilities', 
            'Entertainment', 'Healthcare', 'Education', 
            'Shopping', 'Insurance', 'Other'
        ]
    
    def load_budgets(self):
        if os.path.exists(self.budgets_file):
            with open(self.budgets_file, 'r') as f:
                data = json.load(f)
                return data.get(self.username, {})
        return {}
    
    def save_budgets(self):
        data = {}
        if os.path.exists(self.budgets_file):
            with open(self.budgets_file, 'r') as f:
                data = json.load(f)
        
        data[self.username] = self.budgets
        
        with open(self.budgets_file, 'w') as f:
            json.dump(data, f, indent=4)
    
    def load_transactions(self):
        if os.path.exists(self.transactions_file):
            with open(self.transactions_file, 'r') as f:
                data = json.load(f)
                return data.get(self.username, [])
        return []
    
    def get_current_month(self):
        return datetime.now().strftime('%Y-%m')
    
    def set_budget(self):
        print("\n--- Set Monthly Budget ---")
        
        month_input = input("Enter month (YYYY-MM) or press Enter for current month: ").strip()
        if not month_input:
            month_input = self.get_current_month()
        else:
            try:
                datetime.strptime(month_input, '%Y-%m')
            except:
                print("Invalid date format. Use YYYY-MM")
                return
        
        print("\nExpense Categories:")
        for i, cat in enumerate(self.expense_categories, 1):
            print(f"{i}. {cat}")
        
        cat_choice = input("\nSelect category: ").strip()
        try:
            category = self.expense_categories[int(cat_choice) - 1]
        except:
            print("Invalid category.")
            return
        
        amount = input("Enter budget amount: ").strip()
        try:
            amount = float(amount)
            if amount <= 0:
                print("Amount must be greater than 0.")
                return
        except:
            print("Invalid amount.")
            return
        
        if month_input not in self.budgets:
            self.budgets[month_input] = {}
        
        self.budgets[month_input][category] = amount
        self.save_budgets()
        
        print("\nBudget set successfully!")
        print(f"Category: {category}")
        print(f"Month: {month_input}")
        print(f"Budget: {amount}")
    
    def view_budgets(self):
        if not self.budgets:
            print("\nNo budgets set.")
            return
        
        print("\n--- All Budgets ---")
        
        valid_budgets = {}
        invalid_months = []
        
        for month in self.budgets.keys():
            try:
                datetime.strptime(month, '%Y-%m')
                valid_budgets[month] = self.budgets[month]
            except:
                invalid_months.append(month)
        
        if invalid_months:
            print("\nFound invalid month formats. Removing them...")
            self.budgets = valid_budgets
            self.save_budgets()
            print(f"Removed invalid entries: {', '.join(invalid_months)}")
        
        if not self.budgets:
            print("\nNo valid budgets found.")
            return
        
        for month in sorted(self.budgets.keys(), reverse=True):
            print(f"\nMonth: {month}")
            print("-" * 40)
            for category, amount in self.budgets[month].items():
                print(f"  {category}: {amount}")
    
    def check_budget_status(self):
        print("\n--- Check Budget Status ---")
        
        month_input = input("Enter month (YYYY-MM) or press Enter for current month: ").strip()
        if not month_input:
            month_input = self.get_current_month()
        else:
            try:
                datetime.strptime(month_input, '%Y-%m')
            except:
                print("Invalid date format. Use YYYY-MM")
                return
        
        if month_input not in self.budgets:
            print(f"\nNo budget set for {month_input}.")
            return
        
        spending = defaultdict(float)
        
        for t in self.transactions:
            if t['type'] == 'Expense':
                trans_date = datetime.strptime(t['date'], '%Y-%m-%d')
                trans_month = trans_date.strftime('%Y-%m')
                
                if trans_month == month_input:
                    spending[t['category']] += t['amount']
        
        print(f"\n--- Budget Status for {month_input} ---")
        print("-" * 60)
        
        notifications = []
        
        for category, budget_amount in self.budgets[month_input].items():
            spent_amount = spending.get(category, 0)
            remaining = budget_amount - spent_amount
            
            print(f"Category: {category}")
            print(f"  Budget: {budget_amount}")
            print(f"  Spent: {spent_amount}")
            print(f"  Remaining: {remaining}")
            
            if spent_amount > budget_amount:
                overage = spent_amount - budget_amount
                print(f"  Status: EXCEEDED")
                notifications.append(f"{category}: Budget exceeded by {overage}")
            else:
                print(f"  Status: Within budget")
            
            print()
        
        if notifications:
            print("-" * 60)
            print("BUDGET LIMIT NOTIFICATIONS:")
            for notification in notifications:
                print(f"  WARNING: {notification}")
        else:
            print("-" * 60)
            print("All budgets are within limits.")


def main():
    username = input("Enter username: ").strip()
    budget_manager = BudgetManager(username)
    
    while True:
        print("\n=== Budget Management ===")
        print("1. Set Monthly Budget")
        print("2. View All Budgets")
        print("3. Check Budget Status")
        print("4. Exit")
        
        choice = input("Select an option: ").strip()
        
        if choice == '1':
            budget_manager.set_budget()
        elif choice == '2':
            budget_manager.view_budgets()
        elif choice == '3':
            budget_manager.check_budget_status()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()