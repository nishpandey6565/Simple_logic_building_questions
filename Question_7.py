# Question: Create a class named Product with the following requirements:
# 1. Constructor should accept product_name, price and quantity.
# 2. Create a method calculate_total() that calculates the total price (price × quantity).
# 3. Apply a 10% discount if the total price is greater than ₹5,000.
# 4. Display the final amount after applying the discount, if applicable.

class Product:
    def __init__(self,product_name,price,quantity):
        self.product_name=product_name
        self.price=price
        self.quantity=quantity

    def calculate_total(self):
        total = self.price * self.quantity
        if total > 5000:
            discount=total*0.10
        else:
            discount=0
        final_amount=total-discount

        print("Product name:",self.product_name)
        print("Price:",self.price)
        print("Quantity:",self.quantity)
        print("Discount:",discount)
        print("Total:",final_amount)

p=Product("Apple",1000,20)
p.calculate_total()
