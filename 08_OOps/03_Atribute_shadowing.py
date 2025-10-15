class Chai:
    teperature = "hot"
    strength = "Strong"

cutting = Chai()
print(cutting.teperature)

cutting.teperature = "Mild"
print("After Changing " , cutting.teperature)
print("Direct look into the Class " , Chai.teperature)

del cutting.teperature
print(cutting.teperature)