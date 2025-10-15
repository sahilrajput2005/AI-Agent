""" 
You sell different chai sizes.
Instead of writting different formulas everywhere, create a function.
    Task:
        Write calculate_bills(cups , price_per_cup)
        Return Total Bill
        Use this function for multiple orders.

"""

def calculate_bills(cups,price_per_cups):
    return cups * price_per_cups

print(f"Your total bill is {calculate_bills(10,30)}")
