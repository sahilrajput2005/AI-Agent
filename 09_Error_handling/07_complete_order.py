class InvalidChaiError(Exception):pass

def bill(flavor, cups):
    menu = {"masala" : 20, "ginger":40}
    try:
        if flavor not in menu:
            raise InvalidChaiError("That Chai is not available.")
        if not isinstance(cups , int ):
            raise TypeError("No of cups mustbe of number...")
        total = menu[flavor]  * cups
        print(f"your bill of {flavor} chai for {cups} cups is rupees {total} ")
    except Exception as e:
        print("Error: " , e)
    finally:
        print("Thanks for choosing Chai code ")