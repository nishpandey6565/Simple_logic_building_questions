# Create a Product class that initializes name (non-empty string),
# price (positive number), and stock (non-negative integer, default 0). 
# Raise a ValueError for any invalid input during initialization.


class Product:
    def __init__(self, name, price, stock=0):

        # Validate name
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Enter a valid non-empty name")

        # Validate price
        if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be a positive number")

        # Validate stock
        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Stock must be a non-negative integer")

        self.name = name
        self.price = price
        self.stock = stock


# Valid inputs
p1 = Product("Apple", 10000, 2)
p2 = Product("Laptop", 50000)

print(p1.name, p1.price, p1.stock)
print(p2.name, p2.price, p2.stock)
