class Chai:
    origin = "India"

print(Chai.origin)

Chai.isHot = True

print(Chai.isHot)


# Creating objects from class Chai.

masala = Chai()
print(f"Masala : {masala.origin}")
print(f"Is HOt : {masala.isHot}")