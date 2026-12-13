# Online Sales Analysis

A small Python project for an online store. It uses object oriented programming (OOP) to manage products and a customer's shopping cart, and Git and GitHub for version control.

## Project structure

* `product.py` contains the `Product` class
* `product_manager.py` contains the `ProductManager` class
* `cart.py` contains the `Cart` class
* `main.py` is the main script that runs the program
* `github_account_url.txt` has the link to my GitHub account
* `.gitignore` lists the files Git should ignore

## Classes

### Product (`product.py`)
Represents one product in the store.

* Attributes: `name`, `price`, `quantity`
* `display_info()` prints the name, price and quantity of the product
* `update_quantity(new_quantity)` changes the quantity (negative values are not allowed)

### ProductManager (`product_manager.py`)
Manages the list of all available products.

* Attribute: `products` (list of `Product` objects)
* `add_product(product)` adds a product to the list
* `display_products()` prints all products
* `total_inventory_value()` returns the total value of the inventory (price x quantity for every product)
* `remove_product(name)` removes a product by its name

### Cart (`cart.py`)
Manages the customer's shopping cart.

* Attribute: `cart_items` (list of products in the cart)
* `add_to_cart(product)` puts a product into the cart
* `calculate_total()` returns the amount to pay
* `display_cart()` prints all products in the cart

## How to run

```
python main.py
```

The script creates a `ProductManager`, adds five products, then creates a `Cart`, puts three randomly chosen products into it and prints the cart and the total amount to pay.

## Branches

* `main` is the main branch
* `add-product-removal` added the `remove_product` method
* `add-cart-functionality` added the `Cart` class and the cart part of `main.py`

Both branches were merged into `main`. The merge of `add-cart-functionality` had a conflict in `main.py`, which was resolved by keeping the renamed products from `main` and the cart code from the branch.

## Security (.gitignore)

`config.json` contains an API key and a database URL, so it is listed in `.gitignore` and is never committed or pushed to GitHub. Screenshots (`*.png`, `*.jpg`, `screenshots/`) and the Python cache folder `__pycache__/` are ignored as well.

## Author

Erzsebet Frey, https://github.com/elifrey
