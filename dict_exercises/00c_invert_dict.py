"""
=== Exercise 0c: Flip a Dictionary ===

TASK:
Make a NEW dictionary where the keys and values swap places.

All values in the input are different, so nothing gets lost.

EXAMPLES:
{"a": 1, "b": 2}                ->  {1: "a", 2: "b"}
{"cat": "meow", "dog": "woof"}  ->  {"meow": "cat", "woof": "dog"}
{}                              ->  {}

Real-life use: an English -> Spanish dictionary
can become a Spanish -> English dictionary!

HINT:
- Loop over BOTH key and value at the same time with .items():
      for key, value in d.items():
          ...
- In the new dictionary, the value becomes the key:
      flipped[value] = key
"""


def invert_dict(d):
    """
    Swap keys and values.

    Args:
        d: a dictionary with all different values
    Returns:
        A new dictionary with keys and values swapped
    """
    # YOUR CODE HERE
    flipped = {}

    return flipped


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing invert_dict()...")
    print("-" * 40)

    tests = [
        ({"a": 1, "b": 2}, {1: "a", 2: "b"}),
        ({"cat": "meow", "dog": "woof"}, {"meow": "cat", "woof": "dog"}),
        ({}, {}),
        ({"one": "uno", "two": "dos", "three": "tres"},
         {"uno": "one", "dos": "two", "tres": "three"}),
        ({1: 100}, {100: 1}),
    ]

    all_passed = True
    for i, (d, expected) in enumerate(tests, 1):
        result = invert_dict(d)
        if result == expected:
            print(f"Test {i}: PASSED  {d} -> {result}")
        else:
            print(f"Test {i}: FAILED  {d} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
