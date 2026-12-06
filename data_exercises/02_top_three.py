import math
"""
=== Exercise 02: Top Three ===

TASK:
Find the 3 LARGEST numbers in a list.
Return them in a list from biggest to smallest.
Do NOT use max(), sort() or sorted()!

The list always has at least 3 numbers.
Numbers CAN repeat - if 5 appears twice, it can take two places.

EXAMPLES:
[3, 1, 4, 1, 5, 9, 2]   ->  [9, 5, 4]
[10, 20, 30]            ->  [30, 20, 10]
[5, 5, 4, 1]            ->  [5, 5, 4]
[1, 2, 3, 4, 5, 6]      ->  [6, 5, 4]
[-1, -2, -3, -4]        ->  [-1, -2, -3]

HINT:
- This is like second_largest, but with THREE variables:
  first, second, third
- Start with the first 3 numbers. Put them in the right order
  (you can swap two variables like this:  a, b = b, a)
- Then for each of the other numbers, find where it fits:
  - Bigger than first?   Everyone moves down one place:
        third = second
        second = first
        first = num
  - Else bigger than second?   (what moves down now?)
  - Else bigger than third?
- ORDER MATTERS when moving things down! Always move the
  lowest one first, or you will lose a number.
"""


def top_three(numbers):
    """
    Find the 3 largest numbers.

    Args:
        numbers: a list of at least 3 numbers
    Returns:
        A list [first, second, third] from biggest to smallest
    """
    # YOUR CODE HERE
    # DO NOT use max(), sort() or sorted()!
    first = -math.inf
    second = -math.inf
    third = -math.inf
    for i in numbers:
        if i > first:
            third = second
            second = first
            first = i
        elif i > second:
            third = second
            second = i
        elif i > third:
            third = i


    return [first, second, third]


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing top_three()...")
    print("-" * 40)

    tests = [
        ([3, 1, 4, 1, 5, 9, 2], [9, 5, 4]),
        ([10, 20, 30], [30, 20, 10]),
        ([5, 5, 4, 1], [5, 5, 4]),
        ([1, 2, 3, 4, 5, 6], [6, 5, 4]),
        ([-1, -2, -3, -4], [-1, -2, -3]),
        ([30, 20, 10], [30, 20, 10]),
        ([20, 30, 10], [30, 20, 10]),
        ([7, 7, 7, 7], [7, 7, 7]),
        ([1, 100, 2, 99, 3, 98], [100, 99, 98]),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = top_three(input_list)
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
