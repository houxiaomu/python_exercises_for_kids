"""
=== Exercise 01: Group Words by First Letter ===

TASK:
Put words into groups by their FIRST letter.
Return a dictionary:
    key   = the first letter
    value = a LIST of words starting with that letter
            (in the same order they appeared)

EXAMPLES:
["apple", "banana", "avocado", "blueberry", "cherry"]
    ->  {"a": ["apple", "avocado"],
         "b": ["banana", "blueberry"],
         "c": ["cherry"]}

["cat", "car", "cup"]   ->  {"c": ["cat", "car", "cup"]}
[]                      ->  {}

NEW IDEA:
A dictionary value can be a LIST! You can append to it:
    groups["a"].append("apple")

HINT:
- For each word, get its first letter: word[0]
- If that letter is NOT a key yet, create an empty list for it first:
      groups[letter] = []
- Then append the word to that list
"""


def group_by_first_letter(words):
    """
    Group words by their first letter.

    Args:
        words: a list of non-empty words
    Returns:
        A dictionary of letter -> list of words
    """
    # YOUR CODE HERE
    groups = {}

    return groups


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing group_by_first_letter()...")
    print("-" * 40)

    tests = [
        (["apple", "banana", "avocado", "blueberry", "cherry"],
         {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}),
        (["cat", "car", "cup"], {"c": ["cat", "car", "cup"]}),
        ([], {}),
        (["zebra"], {"z": ["zebra"]}),
        (["dog", "egg", "duck", "eel", "dot"],
         {"d": ["dog", "duck", "dot"], "e": ["egg", "eel"]}),
    ]

    all_passed = True
    for i, (words, expected) in enumerate(tests, 1):
        result = group_by_first_letter(words)
        if result == expected:
            print(f"Test {i}: PASSED  {words} -> {result}")
        else:
            print(f"Test {i}: FAILED  {words}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
