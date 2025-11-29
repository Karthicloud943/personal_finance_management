import hashlib
import json
import os
import getpass
from datetime import datetime

class UserAuthentication:
    def __init__(self, users_file='users.json'):
        self.users_file = users_file
        self.current_user = None
        self._load_users()
    
    def _load_users(self):
        """Load users from file or create new file if it doesn't exist"""
        if os.path.exists(self.users_file):
            with open(self.users_file, 'r') as f:
                self.users = json.load(f)
        else:
            self.users = {}
            self._save_users()
    
    def _save_users(self):
        """Save users to file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def _hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register(self):
        """Register a new user"""
        print("\n=== USER REGISTRATION ===")
        
        while True:
            username = input("Enter username (or 'cancel' to exit): ").strip()
            
            if username.lower() == 'cancel':
                print("Registration cancelled.")
                return False
            
            if not username:
                print(" Username cannot be empty. Please try again.")
                continue
            
            if username in self.users:
                print(f" Username '{username}' already exists. Please choose another.")
                continue
            
            break
        
        while True:
            password = getpass.getpass("Enter password: ")
            
            if len(password) < 6:
                print(" Password must be at least 6 characters long.")
                continue
            
            confirm_password = getpass.getpass("Confirm password: ")
            
            if password != confirm_password:
                print(" Passwords do not match. Please try again.")
                continue
            
            break
        
        # Get additional user information
        email = input("Enter email (optional): ").strip()
        
        # Create user account
        self.users[username] = {
            'password': self._hash_password(password),
            'email': email,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'last_login': None
        }
        
        self._save_users()
        print(f"\n User '{username}' registered successfully!")
        return True
    
    def login(self):
        """Login an existing user"""
        print("\n=== USER LOGIN ===")
        
        max_attempts = 3
        attempts = 0
        
        while attempts < max_attempts:
            username = input("Enter username (or 'cancel' to exit): ").strip()
            
            if username.lower() == 'cancel':
                print("Login cancelled.")
                return False
            
            if username not in self.users:
                attempts += 1
                remaining = max_attempts - attempts
                print(f" Invalid username. {remaining} attempt(s) remaining.")
                continue
            
            password = getpass.getpass("Enter password: ")
            hashed_password = self._hash_password(password)
            
            if self.users[username]['password'] == hashed_password:
                self.current_user = username
                self.users[username]['last_login'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self._save_users()
                print(f"\n Welcome back, {username}!")
                return True
            else:
                attempts += 1
                remaining = max_attempts - attempts
                print(f" Invalid password. {remaining} attempt(s) remaining.")
        
        print("\n Maximum login attempts exceeded. Please try again later.")
        return False
    
    def logout(self):
        """Logout current user"""
        if self.current_user:
            print(f"\n User '{self.current_user}' logged out successfully.")
            self.current_user = None
            return True
        else:
            print(" No user is currently logged in.")
            return False
    
    def is_authenticated(self):
        """Check if a user is currently logged in"""
        return self.current_user is not None
    
    def get_current_user(self):
        """Get current logged-in user"""
        return self.current_user
    
    def view_profile(self):
        """View current user's profile"""
        if not self.is_authenticated():
            print(" Please login first.")
            return
        
        user_data = self.users[self.current_user]
        print("\n=== USER PROFILE ===")
        print(f"Username: {self.current_user}")
        print(f"Email: {user_data.get('email', 'Not provided')}")
        print(f"Account Created: {user_data['created_at']}")
        print(f"Last Login: {user_data.get('last_login', 'Never')}")


def main():
    """Main function to demonstrate the authentication system"""
    auth = UserAuthentication()
    
    while True:
        print("\n" + "="*40)
        print("PERSONAL FINANCE MANAGER")
        print("="*40)
        
        if auth.is_authenticated():
            print(f"\n Logged in as: {auth.get_current_user()}")
            print("\n1. View Profile")
            print("2. Logout")
            print("3. Exit")
            
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                auth.view_profile()
            elif choice == '2':
                auth.logout()
            elif choice == '3':
                print("\nThank you for using Personal Finance Manager!")
                break
            else:
                print(" Invalid choice. Please try again.")
        else:
            print("\n1. Register")
            print("2. Login")
            print("3. Exit")
            
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                auth.register()
            elif choice == '2':
                auth.login()
            elif choice == '3':
                print("\nThank you for using Personal Finance Manager!")
                break
            else:
                print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    main()