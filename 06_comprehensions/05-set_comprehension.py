favorite_chai = {
    "Masala Chai", "Green Tea" , "Masala Chai" , "Lemon Tea" , "Green Tea" , "Elaichi Chai"
}

selected_chai = {chai for chai in favorite_chai}
print(selected_chai)

recipes = {
    "Masala Chai" : ["ginger" , "cardemom" , "clove"],
    "Elaichi Chai" : ["cardemom" , "milk"],
    "Spicy Chai" : ["ginger" , "black pepper" , "clove"]
}

unique_spice = {spice for ingredients in recipes.values() for spice in ingredients}

print(unique_spice)
