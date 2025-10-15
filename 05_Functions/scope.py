"""
                Scopes and name Resolution
Local - inside a function
        Enclosing form outer function if needed
global - top level script

Built-in
"""
def serve_chai():
    chai_type = "Masala"  # Local Scope
    print(f"Inside Function {chai_type}")

chai_type = "Lemon"
serve_chai()
print(f"Outsid e function: {chai_type}")


def chai_counter():
    chai_order = "lemon"
    def print_order():
        chai_order = "ginger"
        print("Inner:", chai_order)
    print_order()
    print("Outer: ", chai_order)

chai_order = "Tulsi" #global
chai_counter()
print("Global :" , chai_order)
 