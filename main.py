import random

from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Laptop", 89999.99, 5))
manager.add_product(Product("Wireless Mouse", 2499.50, 25))
manager.add_product(Product("Keyboard", 4999.00, 15))
manager.add_product(Product("Monitor", 21999.00, 8))
manager.add_product(Product("USB Cable", 799.00, 40))

print("\nAll products:")
manager.display_products()

print(f"\nTotal inventory value: {manager.total_inventory_value():.2f} RSD")

# Cart: add three random products from the available products
cart = Cart()
print()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

print()
cart.display_cart()
print(f"Total to pay: {cart.calculate_total():.2f} RSD")
