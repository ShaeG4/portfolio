
def shopping_cart():
    item = input("Enter the item you want to add to the cart:")
    quantity =int(input("Enter the quantity:"))
    price_per_item = float(input(f"Enter the price per item:"))
    total_price = quantity * price_per_item
    print(f" You have added {quantity} {item}s to your cart. The total ccost is ￡{total_price} ")
print("Welcome to the shopping cart program!")
shopping_cart()