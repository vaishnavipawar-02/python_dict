# Dictionary to store car details
car = {
    101: {
        "name": "BMW",
        "price": 5000000,
        "qty": 2,
        "colour": ["Black", "White"],
        "modelno": ["M1", "M2"]
    },

    102: {
        "name": "Audi",
        "price": 4500000,
        "qty": 3,
        "colour": ["Blue", "Red"],
        "modelno": ["A1", "A2"]
    }
}

# ---------------- ADD NEW CAR ----------------

# Take Car ID
cid = int(input("Enter New Car ID: "))

# Take car details from user
name = input("Enter Car Name: ")
price = int(input("Enter Price: "))
qty = int(input("Enter Quantity: "))

# Take multiple colours and store as list
colour = input("Enter Colours: ").split(",")

# Take multiple model numbers and store as list
modelno = input("Enter Models: ").split(",")

# Add new car into dictionary
car[cid] = {
    "name": name,
    "price": price,
    "qty": qty,
    "colour": colour,
    "modelno": modelno
}

# ---------------- VIEW CAR DETAILS ----------------

print("\nUpdated Car Details")

# Print all car details
for k, v in car.items():
    print(k, "--->", v)



# ------------------------user input--------------------------

# Empty dictionary
car = {}

# Take Car ID
cid = int(input("Enter Car ID: "))

# Take car details
name = input("Enter Car Name: ")
price = int(input("Enter Car Price: "))
qty = int(input("Enter Quantity: "))

# Store multiple colours in list
colour = input("Enter Colours: ").split(",")

# Store multiple model numbers in list
modelno = input("Enter Model Numbers: ").split(",")

# Add data into dictionary
car[cid] = {
    "name": name,
    "price": price,
    "qty": qty,
    "colour": colour,
    "modelno": modelno
}

# Display car details
print("\nCar Details")

# Print each car's information
for k, v in car.items():
    print("Car ID :", k)
    print("Name :", v["name"])
    print("Price :", v["price"])
    print("Quantity :", v["qty"])
    print("Colours :", v["colour"])
    print("Model No :", v["modelno"])