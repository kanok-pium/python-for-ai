

def function_name():
    # Code goes here
    # Must be indented
    pass

function_name()

def calculate_price():
    price = 100
    tax = price * 0.1
    print(f"Total: {price + tax}")

calculate_price()  # Total: 110

# Fails - price doesn't exist outside the function
# print(price)  

discount_rate = 0.15  # Global variable

def apply_discount(price):
    # Can read global variable
    discount = price * discount_rate 
    return price - discount

result = apply_discount(100)
print(result)  # 85.0

def increment():
    # Declare we want to modify the global variable
    global counter  
    counter += 1

# Without parameters (inflexible)
def greet_alice():
    print("Hello, Alice!")

# With parameters (flexible)
def greet(name):
    print(f"Hello, {name}!")

def introduce(name, age):
    print(f"My name is {name}")
    print(f"I am {age} years old")

# Now it works for anyone
greet("Alice")
greet("Bob")
# Call with values
introduce("Alice", 25)
introduce("Bob", 30)

greet_alice()

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

# Use default
greet("Alice")          

# Override default
greet("Bob", "Hi")      
greet("Charlie", "Hey")  

def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")

# Positional arguments (order matters)
create_profile("Alice", 25, "NYC")
# Incorrect order 
# → values are assigned to the wrong parameters
create_profile("Alice", "NYC", 25)

