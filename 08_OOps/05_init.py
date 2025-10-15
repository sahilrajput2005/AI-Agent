class ChaiOrder:
    def __init__(self , type_ , size):
        self.type_ = type_
        self.size = size
    def summery(self):
        return f"{self.size} ml of {self.type_}"

order = ChaiOrder("Masala" , 200)
print(order.summery())

order2 = ChaiOrder("Ginger" , 230)
print(order2.summery())


