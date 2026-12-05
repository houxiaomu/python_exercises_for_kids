"""
=== Exercise 0a: Phone Book Lookup ===

TASK:
You have a phone book stored as a DICTIONARY:
    keys   = names
    values = phone numbers

Look up a name and return the phone number.
If the name is NOT in the phone book, return "Unknown".

EXAMPLE PHONE BOOK:
book = {"Alice": "555-1234", "Bob": "555-9876", "Cindy": "555-5555"}

EXAMPLES:
phone_lookup(book, "Alice")   ->  "555-1234"
phone_lookup(book, "Bob")     ->  "555-9876"
phone_lookup(book, "David")   ->  "Unknown"

WHAT IS A DICTIONARY?
A dictionary stores PAIRS: a key and its value.
    book["Alice"]        ->  "555-1234"
    "Alice" in book      ->  True
    "David" in book      ->  False
    book["David"]        ->  CRASH! (KeyError) - so check first!

HINT:
- Way 1: use `if name in book:` before you look it up
- Way 2: try book.get(name, "Unknown")
         .get() gives back the second value when the key is missing
- Can you do it BOTH ways?
"""


def phone_lookup(book, name):
    """
    Look up a phone number.

    Args:
        book: a dictionary of name -> phone number
        name: the name to look up
    Returns:
        The phone number, or "Unknown" if the name is not in the book
    """
    # YOUR CODE HERE
    number = None

    return number


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing phone_lookup()...")
    print("-" * 40)

    book = {"Alice": "555-1234", "Bob": "555-9876", "Cindy": "555-5555"}

    tests = [
        (book, "Alice", "555-1234"),
        (book, "Bob", "555-9876"),
        (book, "Cindy", "555-5555"),
        (book, "David", "Unknown"),
        (book, "alice", "Unknown"),
        ({}, "Alice", "Unknown"),
    ]

    all_passed = True
    for i, (phone_book, name, expected) in enumerate(tests, 1):
        result = phone_lookup(phone_book, name)
        if result == expected:
            print(f"Test {i}: PASSED  {name!r} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {name!r} -> {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
