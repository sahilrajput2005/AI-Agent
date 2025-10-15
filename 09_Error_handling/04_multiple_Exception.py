def process_order(item , quantity):
    try:
        price = {"masala" : 20 }[item]
        cost = price * quantity
        print(f"Total Cost is {cost}")
    except KeyError:
        print("Sorry that Chai is not on menu")
    except TypeError:
        print("Quantity must be in number ")
    


process_order("Ginger" , 2)
process_order("Masala" , "two")