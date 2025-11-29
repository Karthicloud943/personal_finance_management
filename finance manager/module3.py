import json
import os
from datetime import datetime
from collections import defaultdict

class FinanceReports:
    def __init__(self, username):
        self.username = username
        self.transactions_file = 'transactions.json'
        self.transactions = self.load_transactions()
    
    def load_transactions(self):
        if os.path.exists(self.transactions_file):
            with open(self.transactions_file, 'r') as f:
                data = json.load(f)
                return data.get(self.username, [])
        return []
    
    def convert_to_display_date(self, date_str):
        try:
            date_obj = datetime.strptime(date_str, '%Y-%m-%d')
            return date_obj.strftime('%d-%m-%Y')
        except:
            return date_str
    
    def get_month_year(self, date_str):
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%Y-%m')
    
    def get_year(self, date_str):
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%Y')
    
    def monthly_report(self):
        if not self.transactions:
            print("\nNo transactions found.")
            return
        
        print("\n--- Monthly Report ---")
        month_input = input("Enter month (YYYY-MM) or press Enter for current month: ").strip()
        
        if not month_input:
            month_input = datetime.now().strftime('%Y-%m')
        
        monthly_transactions = []
        
        for t in self.transactions:
            trans_month = self.get_month_year(t['date'])
            if trans_month == month_input:
                monthly_transactions.append(t)
        
        if not monthly_transactions:
            print(f"\nNo transactions found for {month_input}.")
            return
        
        month_obj = datetime.strptime(month_input, '%Y-%m')
        display_month = month_obj.strftime('%B %Y')
        
        print(f"\nReport for: {display_month}")
        print("-" * 90)
        
        monthly_transactions.sort(key=lambda x: x['date'])
        
        print("\nDETAILED TRANSACTIONS:")
        print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<15} {'Description'}")
        print("-" * 90)
        
        total_income = 0
        total_expense = 0
        
        for t in monthly_transactions:
            display_date = self.convert_to_display_date(t['date'])
            amount_str = f"Rs.{t['amount']:.2f}"
            print(f"{display_date:<12} {t['type']:<10} {t['category']:<15} {amount_str:<15} {t['description']}")
            
            if t['type'] == 'Income':
                total_income += t['amount']
            else:
                total_expense += t['amount']
        
        savings = total_income - total_expense
        
        print("-" * 90)
        print(f"\nTotal Income:  Rs.{total_income:.2f}")
        print(f"Total Expense: Rs.{total_expense:.2f}")
        print(f"Savings:       Rs.{savings:.2f}")
        print("-" * 90)
    
    def yearly_report(self):
        if not self.transactions:
            print("\nNo transactions found.")
            return
        
        print("\n--- Yearly Report ---")
        year_input = input("Enter year (YYYY) or press Enter for current year: ").strip()
        
        if not year_input:
            year_input = datetime.now().strftime('%Y')
        
        yearly_transactions = []
        monthly_summary = defaultdict(lambda: {'income': 0, 'expense': 0})
        
        for t in self.transactions:
            trans_year = self.get_year(t['date'])
            trans_month = self.get_month_year(t['date'])
            
            if trans_year == year_input:
                yearly_transactions.append(t)
                if t['type'] == 'Income':
                    monthly_summary[trans_month]['income'] += t['amount']
                else:
                    monthly_summary[trans_month]['expense'] += t['amount']
        
        if not yearly_transactions:
            print(f"\nNo transactions found for {year_input}.")
            return
        
        print(f"\nReport for: {year_input}")
        print("-" * 90)
        
        yearly_transactions.sort(key=lambda x: x['date'])
        
        print("\nDETAILED TRANSACTIONS:")
        print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<15} {'Description'}")
        print("-" * 90)
        
        total_income = 0
        total_expense = 0
        
        for t in yearly_transactions:
            display_date = self.convert_to_display_date(t['date'])
            amount_str = f"Rs.{t['amount']:.2f}"
            print(f"{display_date:<12} {t['type']:<10} {t['category']:<15} {amount_str:<15} {t['description']}")
            
            if t['type'] == 'Income':
                total_income += t['amount']
            else:
                total_expense += t['amount']
        
        print("-" * 90)
        
        print("\nMONTHLY BREAKDOWN:")
        print("-" * 60)
        
        for month in sorted(monthly_summary.keys()):
            month_obj = datetime.strptime(month, '%Y-%m')
            display_month = month_obj.strftime('%B %Y')
            month_income = monthly_summary[month]['income']
            month_expense = monthly_summary[month]['expense']
            month_savings = month_income - month_expense
            print(f"{display_month}: Income: Rs.{month_income:.2f}, Expense: Rs.{month_expense:.2f}, Savings: Rs.{month_savings:.2f}")
        
        savings = total_income - total_expense
        
        print("\n" + "-" * 60)
        print(f"Total Income:  Rs.{total_income:.2f}")
        print(f"Total Expense: Rs.{total_expense:.2f}")
        print(f"Savings:       Rs.{savings:.2f}")
        print("-" * 60)
    
    def overall_summary(self):
        if not self.transactions:
            print("\nNo transactions found.")
            return
        
        print("\n--- Overall Financial Summary ---")
        print("-" * 90)
        
        sorted_transactions = sorted(self.transactions, key=lambda x: x['date'])
        
        print("\nALL TRANSACTIONS:")
        print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<15} {'Description'}")
        print("-" * 90)
        
        total_income = 0
        total_expense = 0
        
        income_by_category = defaultdict(float)
        expense_by_category = defaultdict(float)
        
        for t in sorted_transactions:
            display_date = self.convert_to_display_date(t['date'])
            amount_str = f"Rs.{t['amount']:.2f}"
            print(f"{display_date:<12} {t['type']:<10} {t['category']:<15} {amount_str:<15} {t['description']}")
            
            if t['type'] == 'Income':
                total_income += t['amount']
                income_by_category[t['category']] += t['amount']
            else:
                total_expense += t['amount']
                expense_by_category[t['category']] += t['amount']
        
        print("-" * 90)
        
        print("\nINCOME BY CATEGORY:")
        for category, amount in sorted(income_by_category.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total_income * 100) if total_income > 0 else 0
            print(f"  {category}: Rs.{amount:.2f} ({percentage:.1f}%)")
        
        print("\nEXPENSES BY CATEGORY:")
        for category, amount in sorted(expense_by_category.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total_expense * 100) if total_expense > 0 else 0
            print(f"  {category}: Rs.{amount:.2f} ({percentage:.1f}%)")
        
        savings = total_income - total_expense
        
        print("\n" + "-" * 60)
        print(f"Total Income:  Rs.{total_income:.2f}")
        print(f"Total Expense: Rs.{total_expense:.2f}")
        print(f"Total Savings: Rs.{savings:.2f}")
        
        if total_income > 0:
            savings_rate = (savings / total_income) * 100
            print(f"Savings Rate:  {savings_rate:.1f}%")
        
        print("-" * 60)


def main():
    username = input("Enter username: ").strip()
    reports = FinanceReports(username)
    
    while True:
        print("\n=== Financial Reports ===")
        print("1. Monthly Report")
        print("2. Yearly Report")
        print("3. Overall Summary")
        print("4. Exit")
        
        choice = input("Select an option: ").strip()
        
        if choice == '1':
            reports.monthly_report()
        elif choice == '2':
            reports.yearly_report()
        elif choice == '3':
            reports.overall_summary()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()