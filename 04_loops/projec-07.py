"""
Some chai flavor are out of stock.You want to skip those and stop entirely if someone requests a restricted flavor.
Task:
    * Skip if flavor is "Out of Stock"
    * Break of flavor is "Discontinued"
"""

flavours = ["Ginger" , "Out of Stock" , "Lemon" , "Black" , "Discontinued" , "Tulsi"]
for flavour in flavours:
    if flavour == "Out of Stock":
        continue
    elif flavour == "Discontinued":
        break
    print(f"{flavour} item found")



staff = [("Amit" , 18) , ("Rohan" , 19) , ("Suresh" , 12) , ("Sohan" , 17)]
for name , age in staff:
    if age >= 18:
        print(f"{name} is eligible to manage the staff.")
        break
else:
    print(f"No one is elegible to manage the staff.  ")


  
