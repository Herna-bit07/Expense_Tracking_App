# Expense Tracking Application


from xmlrpc.client import DateTime
from Expense import Expense
from collections import defaultdict
import datetime
import calendar

def main():
    
    print("Expense Tracking Application\n")

    expense_file_path = "expense_log.csv"
    budget = 3000

    # user input expenses
    # expense = get_expense()

    # saving expense to a csv file
    # write_expense_to_file(expense, expense_file_path)

    # read file expenses
    display_expenses(expense_file_path, budget)

    

def get_expense():
    print("User Expense Entry")
    print("------------------\n")

    expense_name = input("enter expense name: ")
    expense_cost = float(input("enter cost of expense: "))
    expense_categories = [
        "Food", 
        "Home", 
        "Work", 
        "Fun", 
        "Misc", 
    ]

    while True:
        print("select the expense category: ")
        for i, category_name in enumerate(expense_categories):
            print(f" {i + 1}. {category_name}") # 1. Food, 2. Home, etc.

        value_range = f"[1 - {len(expense_categories)}]" # [1 - 5]
        selection = int(input(f"enter the category number {value_range}: ")) - 1 # enter the category number [1 - 5]:

        if i in range(len(expense_categories)):
            category_selected = expense_categories[selection]
            new_expense = Expense(name = expense_name, category = category_selected, cost = expense_cost)
            return new_expense
        else:
            print("Invalid category number. Try again")
        

def write_expense_to_file(expense: Expense, expense_file_path): # 'expense: Expense' is a type hint
    print(f"\nWriting User Expense: {expense} to {expense_file_path}")

    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name}, {expense.cost}, {expense.category}\n")


def display_expenses(expense_file_path, budget):
    print("\nDisplaying User Expenses")
    expenses: list[Expense] = [] # contains only items from the Expense class

    # reading the file
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        
        for line in lines:
            expense_name, expense_cost, expense_category = line.strip().split(",")

            line_expense = Expense(name = expense_name, cost = float(expense_cost), category = expense_category)
            
            expenses.append(line_expense)
    
    cost_by_category = defaultdict(float) # dictionary for catagories
    
    for expense in expenses:
        cost_by_category[expense.category] += expense.cost # adds each expense in every catagory

    print("Expenses by catagory")
    for key, cost in cost_by_category.items():
        print(f"  {key}: ${cost:.2f}")

    total_spent = sum([x.cost for x in expenses]) # adds up every catagory
    print(f"\nTotal spent: ${total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"\nBudget remaining: ${remaining_budget:.2f}")

    # todays date
    now = datetime.datetime.now()

    # number of days in current month
    days_in_month = calendar.monthrange(now.year, now.month) [1]

    # calculate number of remaining days in the month
    remaining_days = days_in_month - now.day

    print("Remaining days in the current month: ", remaining_days)

    daily_budget = remaining_budget / remaining_days
    print(f"Budget per day: ${daily_budget:.2f}")

main()