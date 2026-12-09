from functools import reduce
from itertools import groupby
from operator import add

electricity_usage = [
        {"appliance": "Laptop", "room": "Office", "kwh": 1.2},
        {"appliance": "Lamp", "room": "Office", "kwh": 0.3},
        {"appliance": "Fridge", "room": "Kitchen", "kwh": 2.4},
        {"appliance": "TV", "room": "Living Room", "kwh": 1.5},
        {"appliance": "Laptop", "room": "Office", "kwh": 0.8},
        {"appliance": "Air Conditioner", "room": "Living Room", "kwh": 5.0},
        {"appliance": "Fridge", "room": "Kitchen", "kwh": 2.4},
]


# - Calculate Total Electricity Consumption

# Step 1. Create a list containing all the kilowatts-hour

kwh_list = [item["kwh"] for item in electricity_usage]

# Step 2. Sum the kwh values

total_usage = reduce(add, kwh_list)


# ---------------------------------------------------------🍎----------------------------------------------------------------
# - Calculate Consumption per Room

# Step 1. Sort the list electricity_usage by "room"

sorted_rooms = sorted(electricity_usage, key = lambda p:p["room"])

# print(sorted_rooms)

# Step 2. Group the list electricity_usage by room 

grouped_rooms = groupby(sorted_rooms, key= lambda p:p["room"] )

# Step 3. Create a list in which the kwh values of each room will be summed together

total_by_room = [(room, reduce(add , [item["kwh"] for item in items])) for room, items in grouped_rooms] 

message_total_by_room = ""
for room, kwh in total_by_room:
    message_total_by_room += room + " : " + str(kwh) + "\n"

# ---------------------------------------------------------🍎----------------------------------------------------------------
# - Identify the Highest-Consuming Appliance

# Step 1: use the Ternary Operator and reduce()

highest_appliance_calc = reduce( lambda first, second: first if first["kwh"] > second["kwh"] else second, electricity_usage)

highest_appliance = highest_appliance_calc["appliance"]
# ---------------------------------------------------------🍎----------------------------------------------------------------
# - Calculate Average Consumption

# Step 1. Get the total_kwh and divide by len(electricity_usage)

average_consuption = total_usage / len(electricity_usage)


# ---------------------------------------------------------🍎----------------------------------------------------------------
# - Sort Consumption Records

app_kwh =sorted([(item["appliance"], item["kwh"]) for item in electricity_usage ], key= lambda a:a[1], reverse= True)

message_app_kwh = ""
for appliance, kwh in app_kwh:
    message_app_kwh += appliance + " : " + str(kwh) + "\n"
    
# ---------------------------------------------------------🍎----------------------------------------------------------------
# - Calculate Energy Savings (Bonus)

consuption_target = input("Amount of Consuption to be saved in percentage: ")


def calculate_energy_savings(total_usage, consuption_target):
    consuption_to_be_saved =  1 - int(consuption_target)/ 100 
    return total_usage * consuption_to_be_saved


message = f"""
Total Electricity Consumption: {total_usage}

Consumption per Room:
{message_total_by_room}

Highest-Consuming Appliance: {highest_appliance}

Average Consuption: {round(average_consuption, 2)}

Consuption per Appliances from Highest to Lowest:
{message_app_kwh}


Electricity Consumption Goal: {calculate_energy_savings(total_usage, consuption_target)} kwh






"""

print(message)