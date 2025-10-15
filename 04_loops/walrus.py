# value = 14
# remainder = value % 5

# if remainder:
#  print(f"Not Divisible , Remainder is {remainder}")

value = 13

if (remainder := value %5):
    print(f"Not divisible , remainder is {remainder}")

available_size  = ["large" , "medium" , "small"]

if (requested_size:= input("Enter your chai cup size :    ")) in available_size:
    print(f"Serving {requested_size} chai")
else:
    print(f"Size is not available {requested_size}")


