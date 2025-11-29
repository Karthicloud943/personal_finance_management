import json
import os
from datetime import datetime

class FinanceTracker:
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
    
    def save_transactions(self):
        data = {}
        if os.path.exists(self.transactions_file):
            with open(self.transactions_file, 'r') as f:
                data = json.load(f)
        
        data[self.username] = self.transactions
        
        with open(self.transactions_file, 'w') as f:
            json.dump(data, f, indent=4)
    
    def add_transaction(self):
        print("\n--- Add Transaction ---")
        print("1. Income")
        print("2. Expense")
        choice = input("Select type: ")
        
        if choice == '1':
            trans_type = 'Income'
            categories = ['Salary', 'Freelance', 'Business', 'Investment', 'Other']
        elif choice == '2':
            trans_type = 'Expense'
            categories = ['Food', 'Rent', 'Transportation', 'Utilities', 'Entertainment', 'Other']
        else:
            print("Invalid choice.")
            return
        
        print(f"\n{trans_type} Categories:")
        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")
        
        cat_choice = input("Select category: ")
        try:
            category = categories[int(cat_choice) - 1]
        except:
            print("Invalid category.")
            return
        
        amount = input("Enter amount: ")
        try:
            amount = float(amount)
        except:
            print("Invalid amount.")
            return
        
        description = input("Enter description: ")
        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')
        
        transaction_id = len(self.transactions) + 1
        
        transaction = {
            'id': transaction_id,
            'type': trans_type,
            'category': category,
            'amount': amount,
            'description': description,
            'date': date
        }
        
        self.transactions.append(transaction)
        self.save_transactions()
        print("Transaction added successfully!")
    
    def view_transactions(self):
        if not self.transactions:
            print("\nNo transactions found.")
            return
        
        print("\n--- All Transactions ---")
        for t in self.transactions:
            print(f"ID: {t['id']}, Type: {t['type']}, Category: {t['category']}, Amount: {t['amount']}, Date: {t['date']}, Description: {t['description']}")
    
    def update_transaction(self):
        if not self.transactions:
            print("\nNo transactions to update.")
            return
        
        self.view_transactions()
        trans_id = input("\nEnter transaction ID to update: ")
        
        try:
            trans_id = int(trans_id)
            transaction = None
            for t in self.transactions:
                if t['id'] == trans_id:
                    transaction = t
                    break
            
            if not transaction:
                print("Transaction not found.")
                return
            
            print("\nLeave blank to keep current value")
            amount = input(f"New amount (current: {transaction['amount']}): ")
            if amount:
                transaction['amount'] = float(amount)
            
            description = input(f"New description (current: {transaction['description']}): ")
            if description:
                transaction['description'] = description
            
            date = input(f"New date (current: {transaction['date']}): ")
            if date:
                transaction['date'] = date
            
            self.save_transactions()
            print("Transaction updated successfully!")
            
        except:
            print("Invalid input.")
    
    def delete_transaction(self):
        if not self.transactions:
            print("\nNo transactions to delete.")
            return
        
        self.view_transactions()
        trans_id = input("\nEnter transaction ID to delete: ")
        
        try:
            trans_id = int(trans_id)
            for i, t in enumerate(self.transactions):
                if t['id'] == trans_id:
                    confirm = input("Are you sure? (yes/no): ")
                    if confirm.lower() == 'yes':
                        self.transactions.pop(i)
                        self.save_transactions()
                        print("Transaction deleted successfully!")
                    return
            
            print("Transaction not found.")
        except:
            print("Invalid input.")


def main():
    username = input("Enter username: ")
    tracker = FinanceTracker(username)
    
    while True:
        print("\n=== Finance Tracker ===")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            tracker.add_transaction()
        elif choice == '2':
            tracker.view_transactions()
        elif choice == '3':
            tracker.update_transaction()
        elif choice == '4':
            tracker.delete_transaction()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()