'''
                Types of Function
--->    Pure VS Impure function
--->    Resursive function
--->    Lambdas(anonymous function)


'''

def pure_cahi(cups):
    return cups * 10

total_chai = 0

def impure_chai(cups):
    global total_chai
    total_chai += cups


def pour_chai(n):
    if n == 0:
        return "All cups poured"
    print(f"{n} cups left")
    return pour_chai(n-1)

print(pour_chai(19))


#------------------------------------------------
chai_types = ["light" , "kadak" , "ginger" , "kadak"]

strong_chai = list(filter(lambda chai: chai== 'kadak' , chai_types))

print(strong_chai)





