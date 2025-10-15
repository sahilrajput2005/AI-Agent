"""
A local cafe wants a program that suggeests a snack.If a customer asks for cookies or samosa, it donfers the order. Otherwise, it says it;s Not available

Task
    * Take snack nput
    * if it's cookies or samosa confirm the order.
    *Else, show unavailability.
"""

snack = input("Enter your prefered snack -- 'samosa' or 'Cookies' ").lower()
print(f" User Said : {snack}")
if snack == "samosa"  or snack == "cookies":
    print("Order Taken!!!!")
else:
    print("Sorry it's Unavailable ")