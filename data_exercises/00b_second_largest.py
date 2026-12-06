"""
=== Exercise 0b: Second Largest Number ===

TASK:
Find the SECOND largest number in a list.
Do NOT use max(), sort() or sorted()!

The list always has at least 2 numbers, and all numbers are different.

EXAMPLES:
[3, 1, 4, 5, 2]   ->  4
[10, 20]          ->  10
[20, 10]          ->  10
[-5, -1, -10]     ->  -5
[1, 9, 2, 8, 3]   ->  8

HINT:
- Remember find_max? This time you need to remember TWO numbers:
  `largest` and `second`
- Start by comparing the first two numbers to set them up
- Then check every other number:
  - Bigger than largest?  The old largest becomes second,
                          and this number becomes largest
  - Only bigger than second?  It becomes the new second
"""


def second_largest(numbers):
    """
    Find the second largest number in the list.

    Args:
        numbers: a list of at least 2 different numbers
    Returns:
        The second largest number
    """
    # YOUR CODE HERE
    # DO NOT use max(), sort() or sorted()!
    largest = numbers[0]
    second = 0
    for i in range(len(numbers)):
        if numbers[i] > largest:
            second = largest
            largest = numbers[i]
        elif numbers[i] > second and numbers[i] < largest:
            second = numbers[i]

    return second


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing second_largest()...")
    print("-" * 40)

    tests = [
        ([3, 1, 4, 5, 2], 4),
        ([10, 20], 10),
        ([20, 10], 10),
        ([-5, -1, -10], -5),
        ([1, 9, 2, 8, 3], 8),
        ([1, 2, 3, 4, 5], 4),
        ([5, 4, 3, 2, 1], 4),
        ([7, 100, 3, 99], 99),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = second_largest(input_list)
        if result == expected:
            print(f"Test {i}: PASSED  second largest of {input_list} is {result}")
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
