class OutOfIngredientsError(Exception):
    pass

def make_chai(milk, suger):
    if milk == 0 or suger == 0:
        raise OutOfIngredientsError("Missing Milk or Suger")
    print("Chai is ready....")


make_chai(10,0)