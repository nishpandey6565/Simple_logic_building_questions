# Using your Product class, create at least two product instances,
# add a restock(qty) method that increases stock (rejecting non-positive quantities), 
# and define __str__ (or display()) to print each product's name, price, and current stock cleanly.


class Product:
    def __init__(self, name, price, stock=0):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Enter a valid name")

        if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Enter a valid price")

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Enter a valid stock")

        self.name = name
        self.price = price
        self.stock = stock

    def restock(self, qty):
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Enter a valid positive quantity")

        self.stock += qty

    def __str__(self):
        return f"Product: {self.name}, Price: {self.price}, Stock: {self.stock}"


p1 = Product("Bananas", 100, 12)
p2 = Product("Apples", 150, 5)

p1.restock(10)
p2.restock(5)

print(p1)
print(p2)

