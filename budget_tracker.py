# MAC 108 Final Project
# Personal Finance & Budget Tracker
# Author: Tadoe Oo


class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date


class BudgetManager:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def calculate_balance(self):
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total_income += transaction.amount
            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

        return total_income - total_expenses


print("Welcome to Personal Finance & Budget Tracker!")