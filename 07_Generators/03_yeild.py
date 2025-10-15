def chai_customer():
    print("What chai would you want ")
    order = yield
    while True:
        print(f"Preapering {order}")
        order = yield


stall = chai_customer()
next(stall)  #start of generators

stall.send("Masala Chai")
stall.send("Lemon Chai")
stall.send("Ginger Chai")