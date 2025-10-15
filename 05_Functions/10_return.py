def make_chai():
    # return "Here is your masala chai"
    print("Here is your masala chai")
    return 



return_value = make_chai()
print(return_value)


def idle_chaiwala():
    pass

return_value = idle_chaiwala()
print(return_value)

def sold_cups():
    return 120

total = sold_cups()
print(total) 

def chai_status(cups_left):
    if cups_left == 0:
        return "Sorry, chai Over"
    return f"Chai is Ready {cups_left}"



print(chai_status(0))
result = chai_status(23)
print(result ) 