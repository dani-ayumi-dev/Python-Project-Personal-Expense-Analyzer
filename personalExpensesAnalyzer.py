# Personal Expenses Analyzer

# GOAL: Create a Python program that analyzes your expenses and tells you how much money you've spent.

# DESCRIPTION: Imagine you have a list of purchases from the week. 
# Your program calculates the total amount spent, identifies your biggest expense, 
# and tells you how much you spent in each category.

# Important values:

# - How much Money You've Spent
# - Identify the biggest expense
# - How much in each category

from functools import reduce
from itertools import groupby 
from operator import add

# DATASET

expenses = [
    {"item": "Groceries", "category": "Food", "amount": 45.50},
    {"item": "Bus ticket", "category": "Transport", "amount": 5.00},
    {"item": "Lunch", "category": "Food", "amount": 18.00},
    {"item": "Book", "category": "Education", "amount": 35.00},
    {"item": "Uber", "category": "Transport", "amount": 12.50},
]

# 1. Calculate total expenses

# reduce()

amounts = [expense["amount"] for expense in expenses] # list containing the amounts
total_amount = reduce(add, amounts) # total amount


# 2. Calculate expenses by category

# groupby()

sorted_expenses_by_cat = sorted(expenses,  key = lambda expenses: expenses["category"]) # sort the category
grouped_expenses_by_cat = groupby(sorted_expenses_by_cat, key = lambda expenses: expenses["category"]) # grouping all the sets into category


# amount_by_category = [(category, sum(items["amount"] for items in items)) for category, items in grouped_expenses_by_cat] # amount by
amount_by_category = [(category, reduce(add, [items["amount"] for items in items])) for category, items in grouped_expenses_by_cat]

for item in amount_by_category:
    print(item)


# why str(x)? because each element of amount_by_category is a tuple and it cannot be concatenated with a string
message_total_by_cat = ""

for category, total_amount_ in amount_by_category:
    message_total_by_cat += category + " : "+ str(total_amount) +"\n"



# amount_by_category = [('Education', 35.0), ('Food', 63.5), ('Transport', 17.5)]
# sum(iterator)
# reduce(function, iterator)



# Solution using for-loop
# for category, items in grouped_expenses_by_cat:
#     print("a",category)
    
#     for item in items:
#         print(items)
    

# 3. Find the Category with the highest total amount
# print(list(reduce( : result if result > current else current, cat_amount)))
highest_amount_category = reduce(lambda result, current: result if result[1]> current[1] else current, amount_by_category)


[('Education', 35.0), ('Food', 63.5), ('Transport', 17.5)]



# 4. Calculate average expense


# amounts = [expense["amount"] for expense in expenses]
average_expense = reduce(add, amounts) / len(expenses)

# total_amount / count of items

# 5. Sort expenses from highest to lowest

items_and_expenses = [(item["item"], item["amount"]) for item in expenses] #[("item", amount), ("item", amount)...]

# sorted_expenses = sorted(, reverse= True)

sorted_items_and_expenses_ZtoA = sorted(items_and_expenses, key = lambda p:p[1], reverse= True)

# key = lambda p:p[1], reverse=True -> sorts the tuples by the amounts

message_sorted_items_and_expenses =""
for item, amount in sorted_items_and_expenses_ZtoA:
    message_sorted_items_and_expenses += item + " : "+ str(amount) + "\n"






message = f'''


Receipt

Total expenses: 
{total_amount}

Expenses by Category:
{message_total_by_cat}

Category with the highest amount:
{highest_amount_category}

Average Expense: 
{average_expense}

Sort expenses from highest to lowest: 
{message_sorted_items_and_expenses}
'''.upper()

print(message)

