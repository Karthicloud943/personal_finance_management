import sqlite3
import shutil
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name='finance_manager.db'):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
    
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                month TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL
            )
        ''')
        
        self.conn.commit()
    
    def add_user(self, username, password, created_at):
        try:
            self.cursor.execute('''
                INSERT INTO users (username, password, created_at)
                VALUES (?, ?, ?)
            ''', (username, password, created_at))
            self.conn.commit()
            return True
        except:
            return False
    
    def get_user(self, username):
        self.cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        return self.cursor.fetchone()
    
    def add_transaction(self, username, trans_type, category, amount, description, date):
        self.cursor.execute('''
            INSERT INTO transactions (username, type, category, amount, description, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (username, trans_type, category, amount, description, date))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_transactions(self, username):
        self.cursor.execute('SELECT * FROM transactions WHERE username = ?', (username,))
        return self.cursor.fetchall()
    
    def update_transaction(self, trans_id, amount, description, date):
        self.cursor.execute('''
            UPDATE transactions 
            SET amount = ?, description = ?, date = ?
            WHERE id = ?
        ''', (amount, description, date, trans_id))
        self.conn.commit()
    
    def delete_transaction(self, trans_id):
        self.cursor.execute('DELETE FROM transactions WHERE id = ?', (trans_id,))
        self.conn.commit()
    
    def add_budget(self, username, month, category, amount):
        try:
            self.cursor.execute('''
                INSERT INTO budgets (username, month, category, amount)
                VALUES (?, ?, ?, ?)
            ''', (username, month, category, amount))
            self.conn.commit()
            return True
        except:
            self.cursor.execute('''
                UPDATE budgets 
                SET amount = ?
                WHERE username = ? AND month = ? AND category = ?
            ''', (amount, username, month, category))
            self.conn.commit()
            return True
    
    def get_budgets(self, username):
        self.cursor.execute('SELECT * FROM budgets WHERE username = ?', (username,))
        return self.cursor.fetchall()
    
    def backup_data(self):
        print("\n--- Backup Database ---")
        
        backup_folder = 'backups'
        if not os.path.exists(backup_folder):
            os.makedirs(backup_folder)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_file = os.path.join(backup_folder, f'backup_{timestamp}.db')
        
        try:
            shutil.copy2(self.db_name, backup_file)
            print(f"Backup created: {backup_file}")
        except Exception as e:
            print(f"Backup failed: {e}")
    
    def restore_data(self):
        print("\n--- Restore Database ---")
        
        backup_folder = 'backups'
        
        if not os.path.exists(backup_folder):
            print("No backups found.")
            return
        
        backups = [f for f in os.listdir(backup_folder) if f.endswith('.db')]
        
        if not backups:
            print("No backup files found.")
            return
        
        print("\nAvailable backups:")
        for i, backup in enumerate(sorted(backups, reverse=True), 1):
            print(f"{i}. {backup}")
        
        choice = input("\nSelect backup number: ").strip()
        
        try:
            backup_file = sorted(backups, reverse=True)[int(choice) - 1]
            backup_path = os.path.join(backup_folder, backup_file)
            
            confirm = input("Restore this backup? Current data will be replaced. (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                self.conn.close()
                shutil.copy2(backup_path, self.db_name)
                self.conn = sqlite3.connect(self.db_name)
                self.cursor = self.conn.cursor()
                print("Database restored successfully!")
            else:
                print("Restore cancelled.")
        except:
            print("Invalid selection.")
    
    def close(self):
        self.conn.close()


def main():
    db = DatabaseManager()
    
    while True:
        
        print("1. Backup Database")
        print("2. Restore Database")
        print("3. Exit")
        
        choice = input("Select an option: ").strip()
        
        if choice == '1':
            db.backup_data()
        elif choice == '2':
            db.restore_data()
        elif choice == '3':
            db.close()
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()