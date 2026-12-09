# Python Projects involving functools.reduce()

## Project 1: Python Projects: Personal Expense Analyzer

### The challenge:
Create a Python program that analyzes your expenses and tells you how much money you've spent.

#### Description
The program should calculate from a list of purchases from the week using the function ```reduce()```.

The features should include:

- Calculate total expenses	
- Calculate expenses by category	
- Find the most expensive purchase	
- Calculate average expense
- Sort expenses from highest to lowest

#### The Dataset

    expenses = [
        {"item": "Groceries", "category": "Food", "amount": 45.50},
        {"item": "Bus ticket", "category": "Transport", "amount": 5.00},
        {"item": "Lunch", "category": "Food", "amount": 18.00},
        {"item": "Book", "category": "Education", "amount": 35.00},
        {"item": "Uber", "category": "Transport", "amount": 12.50},
    ]

#### Expected Output

The message should display the following informations:

        RECEIPT

    TOTAL EXPENSES: 
    116.0

    EXPENSES BY CATEGORY:
    ('EDUCATION', 35.0)
    ('FOOD', 63.5)
    ('TRANSPORT', 17.5)


    CATEGORY WITH THE HIGHEST AMOUNT:
    ('FOOD', 63.5)

    AVERAGE EXPENSE: 
    23.2

    SORT EXPENSES FROM HIGHEST TO LOWEST: 
    GROCERIES : 45.5
    BOOK : 35.0
    LUNCH : 18.0
    UBER : 12.5
    BUS TICKET : 5.0


Explaining the Code: <button><a href="personalExpensesAnalyzer.py">View the Code</a></button>

<hr>


## Project 2: Home Electricity Consumption Analyzer

### The Challenge

Develop a Python program that analyzes household electricity consumption to identify the appliances and rooms that consume the most energy.

The goal is to practice data processing, aggregation, and functional programming concepts, particularly reduce(), while developing a practical solution to a real-life problem.

### Description

A family wants to understand its electricity consumption and identify opportunities to reduce energy usage.

The program must process a dataset containing household appliances, their locations, and their electricity consumption, measured in kilowatt-hours (kWh).

The system must provide the following functionalities:

- Calculate Total Electricity Consumption

- Calculate Consumption per Room

- Identify the Highest-Consuming Appliance

- Calculate Average Consumption

- Sort Consumption Records: highest to lowest

- Calculate Energy Savings (Bonus): Calculate the amount of electricity the household would need to save to reduce its total consumption by 20%.

### Dataset

The system must process the following dataset:

    electricity_usage = [
        {"appliance": "Laptop", "room": "Office", "kwh": 1.2},
        {"appliance": "Lamp", "room": "Office", "kwh": 0.3},
        {"appliance": "Fridge", "room": "Kitchen", "kwh": 2.4},
        {"appliance": "TV", "room": "Living Room", "kwh": 1.5},
        {"appliance": "Laptop", "room": "Office", "kwh": 0.8},
        {"appliance": "Air Conditioner", "room": "Living Room", "kwh": 5.0},
        {"appliance": "Fridge", "room": "Kitchen", "kwh": 2.4},
    ]

<button><a href="HomeElectricityConsumptionAnalyzer.py">View the Code</a></button>