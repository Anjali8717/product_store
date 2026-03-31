# Design and create an online store for products(name, price).
# Track total products being created.
# Create a static method to calculate discount on each product based on a % parameter

class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name 
        self.price = price 
        Product.count += 1

    def get_info(self):
        print(f"price of the product {self.name} is Rs. {self.price} ")

    @classmethod
    def get_count(cls):
        print(f"number of products in the store {cls.count}")

    @staticmethod
    def calc_discount(price, discount):
        print(f"discounted price = {price - (price*discount/100)}")   

p1 = Product("Phone", 40_000)
p2 = Product("Laptop", 90_000)
p3 = Product("Earbuds",10_000)
p4 = Product("Pen", 10)

p1.get_count()
p1.get_info()
p1.calc_discount(p1.price, 10)
