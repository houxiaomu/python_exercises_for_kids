"""
=== Exercise 0c: Count Above Average ===

TASK:
Count how many numbers are BIGGER than the average of the list.
(Numbers EQUAL to the average do not count.)

If the list is empty, return 0.

EXAMPLES:
[1, 2, 3, 4, 5]     ->  2     (average is 3, and 4, 5 are bigger)
[10, 10, 10]        ->  0     (average is 10, nothing is bigger)
[1, 1, 1, 9]        ->  1     (average is 3, only 9 is bigger)
[5]                 ->  0
[]                  ->  0

HINT:
- This needs TWO loops:
  1. First loop: add up all the numbers to get the total
     average = total / len(numbers)
  2. Second loop: count the numbers that are > average
- Check for an empty list FIRST, or you will divide by zero!
- Try NOT to use sum() - you already know how to add things up!
"""


def count_above_average(numbers):
    """
    Count how many numbers are bigger than the average.

    Args:
        numbers: a list of numbers (can be empty)
    Returns:
        How many numbers are bigger than the average
    """
    # YOUR CODE HERE
    if len(numbers) == 0:
        return 0
    count = 0
    average = 0
    for i in numbers:
        average = average + i

    average = average / len(numbers)

    for j in numbers:
        if j > average:
            count += 1
    return count


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing count_above_average()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3, 4, 5], 2),
        ([10, 10, 10], 0),
        ([1, 1, 1, 9], 1),
        ([5], 0),
        ([], 0),
        ([2, 4], 1),
        ([90, 80, 70, 60, 100], 2),
        ([-3, -1, 0, 4], 1),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = count_above_average(input_list)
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
