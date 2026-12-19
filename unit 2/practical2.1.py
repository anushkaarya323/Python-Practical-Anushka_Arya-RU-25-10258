
# billing_utils.py

# Calculate total price of cart items
def calculate_subtotal(cart):
    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    return subtotal


# Apply tiered discount
def calculate_discount(amount):
    if amount >= 5000:
        discount_rate = 0.20
    elif amount >= 3000:
        discount_rate = 0.15
    elif amount >= 1000:
        discount_rate = 0.10
    else:
        discount_rate = 0.05

    discount = amount * discount_rate
    return discount


# Calculate GST
def calculate_gst(amount, rate=18):
    return amount * rate / 100


# Recursive function to calculate total quantity
def recursive_quantity(cart, index=0):
    if index == len(cart):
        return 0

    return cart[index]["quantity"] + recursive_quantity(
        cart, index + 1
    )


# Find products with low stock
def low_stock_products(inventory):
    return list(
        filter(
            lambda item: item["stock"] < 5,
            inventory.values()
        )
    )


# Display cart using map
def display_cart(cart):
    return list(
        map(
            lambda item: (
                item["name"],
                item["price"],
                item["quantity"],
                item["price"] * item["quantity"]
            ),
            cart
        )
    )


# Update inventory stock
def update_stock(inventory, cart):
    for item in cart:
        inventory[item["code"]]["stock"] -= item["quantity"]


# Display inventory
def display_inventory(inventory):
    print("\n------ STORE INVENTORY ------")

    for code, item in inventory.items():
        print(
            code,
            "|", item["name"],
            "| Price:", item["price"],
            "| Stock:", item["stock"],
            "| Category:", item["category"]
        )
