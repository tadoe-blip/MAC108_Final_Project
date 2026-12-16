# MAC 108 Final Project
# Personal Finance & Budget Tracker
# Author: Tadoe Oo

# Fixed categories using a tuple
CATEGORIES = (
    "Food", "Rent", "Freelance", "Utilities",
    "Entertainment", "Salary", "Transportation", "Other"
)


class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date


class BudgetManager:
    def __init__(self):
        self.transactions = []
        self.unique_categories = set()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.unique_categories.add(transaction.category)

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(
                f"{transaction.date} | "
                f"{transaction.transaction_type} | "
                f"{transaction.category} | "
                f"${transaction.amount:.2f}"
            )

    def filter_transactions(self, category):
        results = []

        for transaction in self.transactions:
            if transaction.category == category:
                results.append(transaction)

        return results

    def calculate_balance(self):
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total_income += transaction.amount
            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

        return total_income - total_expenses

    def show_categories(self):
        print("Categories used:", sorted(self.unique_categories))


print("Welcome to Personal Finance & Budget Tracker!")