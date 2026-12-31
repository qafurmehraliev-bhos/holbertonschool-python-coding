#!/usr/bin/python3
def get_last_n_items(items, n):
    result = []
    start_index = len(items) - n

    for i in range(start_index + 1, len(items)):
        result.append(items[i])

    return result


def display_recent(history):
    print("Full history:", history)
    recent = get_last_n_items(history, 3)
    print("Last 3 items:", recent)


pages = ["home", "about", "products", "cart", "checkout"]
display_recent(pages)
