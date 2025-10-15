"""
you are building a ticket info system for a railway app, Based on seat type, show it's Feature.
Task:
    Input: "Sleeper","AC","general","luxury"
    match using match-case
    Unknown-> show: "invalid show type" 

"""

seat_type = input("Enter your Seat type (sleeper/AC/general/luxury)     ").lower()
match seat_type:
    case "sleeper":
        print("Your Seat Type is Sleeper")
    case "ac":
        print("Your Seat Type is AC")
    case "general":
        print("Your Seat Type is General")
    case "luxury":
        print("Your Seat Type is Luxury")
    case _:
        print("Invalid Seat Type")

