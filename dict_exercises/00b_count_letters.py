"""
=== Exercise 0b: Count Letters ===

TASK:
Count how many times each LETTER appears in a word.
Return a dictionary: letter -> how many times.

EXAMPLES:
"hello"     ->  {"h": 1, "e": 1, "l": 2, "o": 1}
"banana"    ->  {"b": 1, "a": 3, "n": 2}
"aaa"       ->  {"a": 3}
""          ->  {}

HINT:
- You did this before with numbers in list_exercises/03_count_each.py!
  It works the same way with letters.
- Start with an empty dictionary: counts = {}
- For each letter in the word:
  - Already in counts?  add 1
  - Not in counts yet?  set it to 1

BONUS:
Can you do it in ONE line inside the loop using .get()?
    counts[letter] = counts.get(letter, 0) + 1
"""


def count_letters(word):
    """
    Count each letter in a word.

    Args:
        word: a string
    Returns:
        A dictionary of letter -> count
    """
    # YOUR CODE HERE
    counts = {}

    return counts


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing count_letters()...")
    print("-" * 40)

    tests = [
        ("hello", {"h": 1, "e": 1, "l": 2, "o": 1}),
        ("banana", {"b": 1, "a": 3, "n": 2}),
        ("aaa", {"a": 3}),
        ("", {}),
        ("abc", {"a": 1, "b": 1, "c": 1}),
        ("mississippi", {"m": 1, "i": 4, "s": 4, "p": 2}),
    ]

    all_passed = True
    for i, (word, expected) in enumerate(tests, 1):
        result = count_letters(word)
        if result == expected:
            print(f"Test {i}: PASSED  {word!r} -> {result}")
        else:
            print(f"Test {i}: FAILED  {word!r} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
