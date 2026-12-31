cat << 'EOF' > bug_descriptions.md
## Bug 1 - bug1.py
**Intended Behavior**: Calculate the discounted price of an item and print a formatted receipt.
**Issue Type**: Syntax error.
**Notes**: A closing parenthesis is missing on the final `print()` statement inside `print_receipt`.

## Bug 2 - bug2.py
**Intended Behavior**: Check whether each word in a list is a palindrome, ignoring case and spaces.
**Issue Type**: Logical error.
**Notes**: The loop concatenates characters in the original order (`reversed_word + char`) instead of prepending them (`char + reversed_word`), causing every word to return `True`.

## Bug 3 - bug3.py
**Intended Behavior**: Calculate and round the average score for each student in a dictionary.
**Issue Type**: Runtime exception (`ZeroDivisionError`).
**Notes**: The function crashes when a student has an empty list of scores (`len(numbers) == 0`).

## Bug 4 - bug4.py
**Intended Behavior**: Return the last `n` items of a given list.
**Issue Type**: Off-by-one / loop logic error.
**Notes**: Using `start_index + 1` in `range()` skips the first item of the expected slice, returning `n - 1` items instead of `n`.

## Bug 5 - bug5.py
**Intended Behavior**: Add an 18% tax to each price in the shopping cart and print the updated totals.
**Issue Type**: Misuse of data types (`TypeError`).
**Notes**: The `cart_prices` list contains numeric strings instead of floats, causing multiplication and addition operations to fail.
EOF
