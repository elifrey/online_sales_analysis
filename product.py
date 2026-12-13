class Product:
    """A single product in the online store."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Print the product name, price and quantity."""
        print(f"Product: {self.name} | Price: {self.price:.2f} RSD | Quantity: {self.quantity}")

    def update_quantity(self, new_quantity):
        """Change the quantity of the product. Negative values are not allowed."""
        if new_quantity < 0:
            print("Quantity cannot be negative.")
            return
        self.quantity = new_quantity
        print(f"Quantity of {self.name} updated to {self.quantity}.")
