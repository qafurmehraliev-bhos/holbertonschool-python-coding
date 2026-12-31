#!/usr/bin/python3
def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0:
        return 0
    
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price


def print_receipt(item_name, price, discount):
    final = calculate_discount(price, discount)
    print(f"Item: {item_name}")
    print(f"Original Price: ${price:.2f}")
    print(f"Final Price: ${final:.2f}"
    # Missing closing parenthesis above


print_receipt("Keyboard", 50.0, 20)
