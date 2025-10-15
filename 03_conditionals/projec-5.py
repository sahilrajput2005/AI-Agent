"""
You run an online tea store.
if the order amount is more than 300, delivery is free;
otherwise, i costs $300.
Task
    *Input: order_amount
    *Use ternary operator to decide delivery fee
"""
order_amount = int(input("Enter Your Order Amount "))
delivery_fee = 0 if order_amount > 300 else 30

print(f"Your delivery amount is {delivery_fee}")