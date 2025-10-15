# chai = "Ginger Chai"

# def prepare_chai(order):
#     print("Prepering" , order)


# prepare_chai(chai)
# print(chai)
"""
Different parameter that we can pass in a function:
------------ Args
------------*kwargs

"""

chai = [1,2,3]

def edit_cups(cup):
    cup[1] = 42

edit_cups(chai)
print(chai)



def make_chai(tea , milk , suger):
    print(tea, milk , suger)

make_chai("Dargelling" , "Yes" , "Low")    #this is positional argumnt where we need to send the data based according the postition specified


make_chai(tea="green" , suger="Medium" , milk="No") #This is positional argument where we have to pass the data with the specific keyword.


def special_chai(*ingredients , **extras):
    print("Ingridents" , ingredients)
    print("Extras" , extras)

special_chai("Cinnamon" , "Cardemom" , sweetneer="Honey" , foam="yes")


