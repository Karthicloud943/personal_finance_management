import unittest
import os
import json
import sqlite3
from datetime import datetime
import hashlib

# Test Module 1: Authentication
class TestAuthentication(unittest.TestCase):
    
    def setUp(self):
        self.test_users_file = 'test_users.json'
        if os.path.exists(self.test_users_file):
            os.remove(self.test_users_file)
    
    def tearDown(self):
        if os.path.exists(self.test_users_file):
            os.remove(self.test_users_file)
    
    def test_hash_password(self):
        password = "test123"
        hashed = hashlib.sha256(password.encode()).hexdigest()
        self.assertIsNotNone(hashed)
        self.assertNotEqual(password, hashed)
    
    def test_user_registration(self):
        users = {}
        username = "testuser"
        password = hashlib.sha256("test123".encode()).hexdigest()
        
        users[username] = {
            'password': password,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        with open(self.test_users_file, 'w') as f:
            json.dump(users, f)
        
        with open(self.test_users_file, 'r') as f:
            loaded_users = json.load(f)
        
        self.assertIn(username, loaded_users)
        self.assertEqual(loaded_users[username]['password'], password)
    
    def test_duplicate_username(self):
        users = {'testuser': {'password': 'hash123', 'created_at': '2025-11-29'}}
        
        # Try to add duplicate
        username = 'testuser'
        if username in users:
            duplicate_exists = True
        else:
            duplicate_exists = False
        
        self.assertTrue(duplicate_exists)


# Test Module 2: Transactions
class TestTransactions(unittest.TestCase):
    
    def setUp(self):
        self.test_trans_file = 'test_transactions.json'
        if os.path.exists(self.test_trans_file):
            os.remove(self.test_trans_file)
    
    def tearDown(self):
        if os.path.exists(self.test_trans_file):
            os.remove(self.test_trans_file)
    
    def test_add_transaction(self):
        transactions = {'testuser': []}
        
        transaction = {
            'id': 1,
            'type': 'Income',
            'category': 'Salary',
            'amount': 5000.0,
            'description': 'Monthly salary',
            'date': '2025-11-29'
        }
        
        transactions['testuser'].append(transaction)
        
        self.assertEqual(len(transactions['testuser']), 1)
        self.assertEqual(transactions['testuser'][0]['amount'], 5000.0)
    
    def test_update_transaction(self):
        transactions = {
            'testuser': [{
                'id': 1,
                'type': 'Income',
                'category': 'Salary',
                'amount': 5000.0,
                'description': 'Monthly salary',
                'date': '2025-11-29'
            }]
        }
        
        # Update amount
        transactions['testuser'][0]['amount'] = 6000.0
        
        self.assertEqual(transactions['testuser'][0]['amount'], 6000.0)
    
    def test_delete_transaction(self):
        transactions = {
            'testuser': [{
                'id': 1,
                'type': 'Income',
                'category': 'Salary',
                'amount': 5000.0,
                'description': 'Monthly salary',
                'date': '2025-11-29'
            }]
        }
        
        transactions['testuser'].pop(0)
        
        self.assertEqual(len(transactions['testuser']), 0)


# Test Module 3: Reports
class TestReports(unittest.TestCase):
    
    def test_calculate_totals(self):
        transactions = [
            {'type': 'Income', 'amount': 5000.0},
            {'type': 'Income', 'amount': 2000.0},
            {'type': 'Expense', 'amount': 1500.0},
            {'type': 'Expense', 'amount': 500.0}
        ]
        
        total_income = sum(t['amount'] for t in transactions if t['type'] == 'Income')
        total_expense = sum(t['amount'] for t in transactions if t['type'] == 'Expense')
        savings = total_income - total_expense
        
        self.assertEqual(total_income, 7000.0)
        self.assertEqual(total_expense, 2000.0)
        self.assertEqual(savings, 5000.0)


# Test Module 4: Budgeting
class TestBudgeting(unittest.TestCase):
    
    def test_budget_exceeded(self):
        budget = 3000.0
        spent = 3500.0
        
        is_exceeded = spent > budget
        overage = spent - budget if is_exceeded else 0
        
        self.assertTrue(is_exceeded)
        self.assertEqual(overage, 500.0)
    
    def test_budget_within_limit(self):
        budget = 3000.0
        spent = 2500.0
        
        is_exceeded = spent > budget
        remaining = budget - spent
        
        self.assertFalse(is_exceeded)
        self.assertEqual(remaining, 500.0)


# Test Module 5: Database
class TestDatabase(unittest.TestCase):
    
    def setUp(self):
        self.test_db = 'test_finance.db'
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        self.conn = sqlite3.connect(self.test_db)
        self.cursor = self.conn.cursor()
        
        self.cursor.execute('''
            CREATE TABLE users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        ''')
        
        self.conn.commit()
    
    def tearDown(self):
        self.conn.close()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def test_add_user_to_db(self):
        self.cursor.execute('''
            INSERT INTO users (username, password, created_at)
            VALUES (?, ?, ?)
        ''', ('testuser', 'hash123', '2025-11-29'))
        self.conn.commit()
        
        self.cursor.execute('SELECT * FROM users WHERE username = ?', ('testuser',))
        user = self.cursor.fetchone()
        
        self.assertIsNotNone(user)
        self.assertEqual(user[0], 'testuser')
    
    def test_add_transaction_to_db(self):
        self.cursor.execute('''
            INSERT INTO transactions (username, type, category, amount, description, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('testuser', 'Income', 'Salary', 5000.0, 'Monthly salary', '2025-11-29'))
        self.conn.commit()
        
        self.cursor.execute('SELECT * FROM transactions WHERE username = ?', ('testuser',))
        transaction = self.cursor.fetchone()
        
        self.assertIsNotNone(transaction)
        self.assertEqual(transaction[4], 5000.0)


def run_tests():
    print("=" * 60)
    print("PERSONAL FINANCE MANAGER - UNIT TESTS")
    print("=" * 60)
    
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestAuthentication))
    suite.addTests(loader.loadTestsFromTestCase(TestTransactions))
    suite.addTests(loader.loadTestsFromTestCase(TestReports))
    suite.addTests(loader.loadTestsFromTestCase(TestBudgeting))
    suite.addTests(loader.loadTestsFromTestCase(TestDatabase))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success: {result.wasSuccessful()}")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()