#!/usr/bin/python3
def is_palindrome(word):
    cleaned = word.lower().replace(" ", "")
    reversed_word = ""

    for char in cleaned:
        reversed_word = reversed_word + char

    if cleaned == reversed_word:
        return True
    else:
        return False


def check_words(word_list):
    results = {}
    for w in word_list:
        results[w] = is_palindrome(w)
    return results


words = ["level", "python", "race car", "hello"]
print(check_words(words))
