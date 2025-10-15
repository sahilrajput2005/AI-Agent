def chai_flavor(flavor ="masala"):
    """
    Returns the flavor of Chai.
    """
    return flavor

print(chai_flavor.__doc__)
print(chai_flavor.__name__)


def generate_bill(chai=0 , samosa = 0): 
    """
    Calculates and returns the bills based on the snakes ordered.
    """
    total = chai * 10 + samosa * 15
    return total , "Thank you for visiting chaicode.com"


