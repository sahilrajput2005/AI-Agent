"""
 You are preapering an order summery with customer names and their total bill.
    Taks:
    * Use two lists one for names and one for bills.
    Print: "[Name] paid [Amount]"
"""
names= ["Hitesh" , "Sahil" , "Saurabh" , "Subhash" , "Pritam" , "Dinesh"]
amounts = [20 , 34, 60 ,29 , 26]

for name , amount in zip(names ,amounts):
    print(f"{name}  paid {amount} rupees")

    
