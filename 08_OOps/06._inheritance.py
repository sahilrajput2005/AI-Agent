class BaseChai:
    def __init__(self, type_):
        self.type = type_


    def prepare(self):
        print(f"Preapering {self.type} chai.....")
         
class MasalaChai(BaseChai):
    def add_spices(self):
        print("Adding cardamom , ginger and cloves.")


class ChaiShop:
    Chai_cls = BaseChai
    def __init__(self):
        self.chai = self.Chai_cls("Regueler")
    
    def serve(self):
        print(f"Serving {self.chai.type} chai in the shop ")
        self.chai.prepare()

class FancyChaiShop(ChaiShop):
    Chai_cls = MasalaChai

shop = ChaiShop()
fancy = FancyChaiShop()
shop.serve()
fancy.serve()
fancy.chai.add_spices()