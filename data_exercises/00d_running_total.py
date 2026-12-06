"""
=== Exercise 0d: Running Total ===

TASK:
Make a NEW list where each number is the total of everything
up to that point (including itself).

This is like a piggy bank: each day you add some coins,
and you write down how much is in the bank now.

EXAMPLES:
[1, 2, 3]          ->  [1, 3, 6]
                        1 = 1
                        3 = 1 + 2
                        6 = 1 + 2 + 3
[5, 5, 5, 5]       ->  [5, 10, 15, 20]
[10]               ->  [10]
[]                 ->  []
[3, -1, 4]         ->  [3, 2, 6]

HINT:
- Keep a variable `total` that starts at 0
- For each number:
  - add it to total
  - append total to your result list
- Only ONE loop is needed!
"""


def running_total(numbers):
    """
    Build a list of running totals.

    Args:
        numbers: a list of numbers (can be empty)
    Returns:
        A new list of running totals
    """
    # YOUR CODE HERE
    total = 0
    result = []
    for i in numbers:
        total += i
        result.append(total)
    return result


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing running_total()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], [1, 3, 6]),
        ([5, 5, 5, 5], [5, 10, 15, 20]),
        ([10], [10]),
        ([], []),
        ([3, -1, 4], [3, 2, 6]),
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        ([100, 0, 50], [100, 100, 150]),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = running_total(input_list)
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
