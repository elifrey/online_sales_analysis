class Cart:
    """The customer's shopping cart."""

    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        """Put a product into the cart."""
        self.cart_items.append(product)
        print(f"{product.name} added to cart.")

    def calculate_total(self):
        """Return the amount to pay for everything in the cart."""
        return sum(item.price for item in self.cart_items)

    def display_cart(self):
        """Print all products that are in the cart."""
        if not self.cart_items:
            print("The cart is empty.")
            return
        print("Products in cart:")
        for item in self.cart_items:
            print(f"- {item.name}: {item.price:.2f} RSD")
