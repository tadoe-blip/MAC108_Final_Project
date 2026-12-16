# Personal Finance & Budget Tracker

**Author:** Tadoe Oo

**Course:** MAC 108 – Final Project

**College:** LaGuardia Community College

**Semester:** Fall 2026

## Project Description

The Personal Finance & Budget Tracker is a Python program
that helps users manage their income and expenses, track
transactions, and calculate their remaining balance.

I chose this project because personal finance and budgeting
are important skills, especially for college students who
are managing their own expenses.

## Features

- Add income and expense transactions
- View transaction history
- Organize transactions by category
- Calculate net balance
- Convert USD into other currencies using an exchange rate API
- Handle invalid user inputs and connection errors

## Python Concepts Used

- Classes and objects
- Functions and methods
- Lists, tuples, dictionaries, and sets
- For loops and while loops
- Conditional statements
- Exception handling
- API integration and JSON data

## Requirements

- Python 3
- requests library
- Internet connection for currency conversion

## How to Run

Install the required library:

```bash
python3 -m pip install requests
```

Run the program:

```bash
python3 budget_tracker.py
```

## Main Menu

1. Add Transaction
2. View Transactions
3. Calculate Net Balance
4. Currency Conversion
5. Exit

## API

This project uses ExchangeRate-API to retrieve current
available exchange rates for currency conversion.

https://open.er-api.com/v6/latest/USD

## Testing

The following features were successfully tested:

- Adding income and expenses
- Viewing transactions
- Calculating net balance
- Currency conversion
- Invalid currency codes
- Invalid transaction amounts
- Invalid menu options
- Exiting the program

## Future Improvements

- Save transactions permanently
- Add monthly spending reports
- Add charts for income and expenses
- Create a graphical user interface