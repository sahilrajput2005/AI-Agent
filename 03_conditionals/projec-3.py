"""
A tea stall offers different prices for different cup sizes.
Write a program that calculates the price based on size.
Task:
    * Input "small","medium","large"
    * Small-> $10 , Medium-> 15 , Large-> 20
    * If invalid: show "Unknown cup Size"

"""

size = input("Enter your prefered cup size (Small/Medium/Large)").lower()
if size == 'small':
    print("Your Price is 10 rupees")
elif size == 'medium':
    print("Your Price is 15 rupees")
elif size == 'large':
    print("Your Price is 20 rupees")
else:
    print("Unknown Cup size")