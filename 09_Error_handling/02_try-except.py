chai_menu = {"masala" : 30,
             "ginger": 20,
             "lemon":25}
try:
    chai_menu["elaichi"]
except KeyError:
    print("The Key that you are trying to  access does not exists-")

print("Hello Chai Code")