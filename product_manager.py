class ProductManager:
    """Keeps the list of all available products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a new product to the list."""
        self.products.append(product)
        print(f"Added: {product.name}")

    def display_products(self):
        """Print information about every product."""
        if not self.products:
            print("No products available.")
            return
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        """Return the total value of all products (price x quantity)."""
        return sum(product.price * product.quantity for product in self.products)

    def remove_product(self, name):
        """Remove a product from the list by its name."""
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print(f"Removed: {name}")
                return True
        print(f"Product '{name}' was not found.")
        return False
