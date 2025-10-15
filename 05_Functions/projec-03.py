"""
You're building a simple app that registers users.
You want to separate concerns :getting input, validating it , and saving it.
Task:
    * Write registered_user() that calls:
        . get_input()
        . validate_input()
        . save_to db

"""
def get_input():
    name = input("Enter your name:  ")
    return name

def validate_user(name):
    if name.isalpha():
        return True, name

def save_to_db(val , name):
    if val == True:
        with open( "name.txt" , "w") as file:
            file.write(name)

def registered_user():
    val, name = validate_user(get_input())
    save_to_db(val, name)


registered_user()
print("User registered Successfully")
