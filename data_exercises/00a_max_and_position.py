"""
=== Exercise 0a: Max and Its Position ===

TASK:
Find the LARGEST number in a list AND the position (index) where it is.
Return BOTH as a tuple: (largest, index)

If the largest number appears more than once, return the FIRST position.
Do NOT use max() or .index()!

EXAMPLES:
[3, 1, 4, 1, 5]   ->  (5, 4)
[10, 20, 30]      ->  (30, 2)
[7]               ->  (7, 0)
[9, 2, 9]         ->  (9, 0)     <- first 9 is at index 0
[-5, -1, -10]     ->  (-1, 1)

WHAT IS A TUPLE?
A tuple is like a list, but uses ( ) and cannot be changed.
You can return two values at once like this:
    return (largest, position)

HINT:
- Same as find_max, but also remember WHERE you found the largest
- Use range(len(numbers)) to loop with an index
- Use > (not >=) so you keep the FIRST position when there is a tie
"""


def max_and_position(numbers):
    """
    Find the largest number and its index.

    Args:
        numbers: a list of numbers (at least 1 number)
    Returns:
        A tuple (largest, index)
    """
    # YOUR CODE HERE
    # DO NOT use max() or .index()!
    largest = numbers[0]
    position = 0
    for i in range(len(numbers)):
        if numbers[i] > largest:
            largest = numbers[i]
            position = i
    return (largest, position)


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing max_and_position()...")
    print("-" * 40)

    tests = [
        ([3, 1, 4, 1, 5], (5, 4)),
        ([10, 20, 30], (30, 2)),
        ([7], (7, 0)),
        ([9, 2, 9], (9, 0)),
        ([-5, -1, -10], (-1, 1)),
        ([1, 8, 3, 8, 8], (8, 1)),
        ([50, 40, 30], (50, 0)),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = max_and_position(input_list)
        if result == expected:
            print(f"Test {i}: PASSED  {input_list} -> {result}")
        else:
            print(f"Test {i}: FAILED  {input_list} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
