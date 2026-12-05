"""
=== Exercise 03: Common Elements (Meet the Set!) ===

TASK:
Find the things that are in BOTH lists.
Return them as a SET.

EXAMPLES:
[1, 2, 3, 4],  [3, 4, 5, 6]               ->  {3, 4}
["cat", "dog"], ["dog", "fish"]           ->  {"dog"}
[1, 2],  [3, 4]                           ->  set()     (empty set)
[1, 1, 2, 2],  [2, 2, 2]                  ->  {2}

WHAT IS A SET?
A set is like a bag where every item appears only ONCE.
    s = set()            # an empty set (NOT {} - that's an empty dict!)
    s.add(5)
    s.add(5)             # adding again does nothing
    print(s)             # {5}
    5 in s               # True - and this check is SUPER fast!

    set([1, 1, 2, 3])    # {1, 2, 3}  - turn a list into a set

HINT:
- Way 1 (with a loop):
  Make a set from list_b. Then for each item in list_a,
  if it is in that set, add it to your result set.
- Way 2 (the set way):
  set(list_a) & set(list_b)     (& means "in both")
- Try Way 1 first, then Way 2!
"""


def common_elements(list_a, list_b):
    """
    Find items that are in both lists.

    Args:
        list_a: a list
        list_b: a list
    Returns:
        A set of items found in both lists
    """
    # YOUR CODE HERE
    common = set()

    return common


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing common_elements()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3, 4], [3, 4, 5, 6], {3, 4}),
        (["cat", "dog"], ["dog", "fish"], {"dog"}),
        ([1, 2], [3, 4], set()),
        ([1, 1, 2, 2], [2, 2, 2], {2}),
        ([], [1, 2, 3], set()),
        (["a", "b", "c"], ["c", "b", "a"], {"a", "b", "c"}),
    ]

    all_passed = True
    for i, (a, b, expected) in enumerate(tests, 1):
        result = common_elements(a, b)
        if result == expected:
            print(f"Test {i}: PASSED  {a} & {b} -> {result}")
        else:
            print(f"Test {i}: FAILED  {a} & {b} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
