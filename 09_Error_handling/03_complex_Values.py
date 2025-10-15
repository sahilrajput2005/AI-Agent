def serve_chai(favour):
    try:
        print(f"Preapeering {favour} Chai")
        if favour == "unknown":
            raise ValueError("We don't knoow that flavor")
    except ValueError as e:
        print("Error: ", e)
    else:
        print(f"{favour} Chai is served...")
    finally:
        print("Next Customer Please")


serve_chai("Masala")
serve_chai("unknown")