#!/usr/bin/python3
def add_tax(prices, tax_rate):
    updated_prices = []

    for price in prices:
        total = price + (price * tax_rate)
        updated_prices.append(round(total, 2))

    return updated_prices


def format_cart(items):
    print("Calculating totals with 18% tax...")
    final_prices = add_tax(items, 0.18)
    for p in final_prices:
        print(f"Total: {p} AZN")


cart_prices = ["10.5", "20.0", "5.25"]
format_cart(cart_prices)
