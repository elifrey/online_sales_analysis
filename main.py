import random

from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Gaming Laptop", 89999.99, 3))
manager.add_product(Product("Wireless Mouse", 2499.50, 30))
manager.add_product(Product("Mechanical Keyboard", 4999.00, 12))
manager.add_product(Product("27 inch Monitor", 21999.00, 6))
manager.add_product(Product("USB C Cable", 799.00, 50))

# Cart: add three random products from the available products
cart = Cart()
print()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

print()
cart.display_cart()
print(f"Total to pay: {cart.calculate_total():.2f} RSD")
