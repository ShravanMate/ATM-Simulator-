class InsufficientFundsError(Exception): pass
class AuthenticationError(Exception): pass

class ATM:
    def __init__(self, balance=0):
        self.balance = balance
        self.details = {
            "akash": "1234",
            "vijay": "5678",
            "ajay": "9101"
        }
        self.transactions = []

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive!")
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance !")
        self.balance -= amount
        self.transactions.append(f"Withdrew: {amount}")
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive!")
        self.balance += amount
        self.transactions.append(f"Deposited: {amount}")
        return self.balance

    def check_balance(self):
        return self.balance

    def view_transactions(self):
        return self.transactions

atm = ATM()
print("Welcome to the ATM!")
sug = input("Enter 1 for existing user and 2 for new user: ")

if sug == "1":
    name = input("Enter your name: ")
    try:
        if name not in atm.details:
            raise AuthenticationError("Name not found ")
        pin = input("Enter your pin: ")
        if pin != atm.details[name]:
            raise AuthenticationError("Incorrect PIN ")
        print("Login successful ")
    except AuthenticationError as e:
        print("Error:", e)
        exit()

elif sug == "2":
    name = input("Enter your name: ")
    pin = input("Set your pin: ")
    atm.details[name] = pin
    print("Registration successful , You can now log in.")

while True:
    op = input("\nEnter operation (withdraw/deposit/balance/transactions/exit): ")
    try:
        if op == "exit":
            print("Thank you for using ATM!")
            break
        elif op == "withdraw":
            amount = int(input("Enter amount: "))
            print("New balance:", atm.withdraw(amount))
        elif op == "deposit":
            amount = int(input("Enter amount: "))
            print("New balance:", atm.deposit(amount))
        elif op == "balance":
            print("Current balance:", atm.check_balance())
        elif op == "transactions":
            print("Transactions:", atm.view_transactions())
        else:
            print("Invalid operation ")
    except ValueError as ve:
        print("Error:", ve)
    except InsufficientFundsError as ie:
        print("Error:", ie)
    except Exception as e:
        print("Unexpected error:", e)