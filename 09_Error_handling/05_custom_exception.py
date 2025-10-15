def brew_chai(flavor):
    if flavor not in ["masala", "ginger" , "elaichi"]:
        raise ValueError("Unsupported Chai flavour.........")
    print(f"brewing {flavor} Chai ..... ")

brew_chai("mint")