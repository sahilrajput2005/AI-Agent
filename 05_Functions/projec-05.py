"""
Your shop adds 10%VAT on every order.
You want this to be consistant and traceble.
Task:
    Write add_vat(price , vat_rate)
    Use it to compute final price
"""
def add_vat(price , vat_rate):
    return price * (100 + vat_rate ) / 100

orders = [100,124 , 145, 124]

for order in orders:
    final_amount = add_vat(order , 10)
    print(f"Your Final price is {final_amount}")