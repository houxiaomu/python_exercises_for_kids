"""
=== Exercise 05: Binary Search (Challenge!) ===

TASK:
Find the POSITION (index) of a number in a SORTED list.
If the number is not in the list, return -1.
Do NOT use .index() or the `in` keyword on the list,
and do NOT check every number one by one!

THE BIG IDEA:
Remember the number guessing game? "I'm thinking of a number from 1 to 100."
The smart way is to guess 50 first. If the answer is "too high",
you never need to check 51-100 again! Each guess cuts the range in HALF.

Binary search does the same thing with a sorted list.

Let's find 23 in [2, 5, 8, 12, 16, 23, 38, 56, 72]:

  low=0, high=8  ->  middle=4, numbers[4]=16  ->  16 < 23, look RIGHT
  low=5, high=8  ->  middle=6, numbers[6]=38  ->  38 > 23, look LEFT
  low=5, high=5  ->  middle=5, numbers[5]=23  ->  FOUND! return 5

Only 3 checks instead of 6!

EXAMPLES:
[2, 5, 8, 12, 16, 23, 38, 56, 72],  23   ->  5
[1, 3, 5, 7, 9],  1                       ->  0
[1, 3, 5, 7, 9],  9                       ->  4
[1, 3, 5, 7, 9],  4                       ->  -1
[],  5                                    ->  -1

HINT:
- Keep two markers: low = 0 and high = len(numbers) - 1
- While low <= high:
  - middle = (low + high) // 2      (// means divide and round down)
  - If numbers[middle] is the target  ->  return middle
  - If numbers[middle] is too small   ->  low = middle + 1
  - If numbers[middle] is too big     ->  high = middle - 1
- If the loop ends, the target is not there: return -1
"""


def binary_search(numbers, target):
    """
    Find the index of target in a sorted list using binary search.

    Args:
        numbers: a sorted list of different numbers (can be empty)
        target: the number to look for
    Returns:
        The index of target, or -1 if not found
    """
    # YOUR CODE HERE
    # DO NOT use .index(), `in`, or a loop over every number!
    low = 0
    high = len(numbers) - 1

    return -1


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing binary_search()...")
    print("-" * 40)

    big_list = list(range(0, 1000, 2))  # [0, 2, 4, ..., 998]

    tests = [
        ([2, 5, 8, 12, 16, 23, 38, 56, 72], 23, 5),
        ([1, 3, 5, 7, 9], 1, 0),
        ([1, 3, 5, 7, 9], 9, 4),
        ([1, 3, 5, 7, 9], 5, 2),
        ([1, 3, 5, 7, 9], 4, -1),
        ([1, 3, 5, 7, 9], 100, -1),
        ([1, 3, 5, 7, 9], -5, -1),
        ([], 5, -1),
        ([42], 42, 0),
        (big_list, 500, 250),
        (big_list, 501, -1),
    ]

    all_passed = True
    for i, (numbers, target, expected) in enumerate(tests, 1):
        result = binary_search(numbers, target)
        shown = numbers if len(numbers) <= 10 else "[0, 2, 4, ..., 998]"
        if result == expected:
            print(f"Test {i}: PASSED  find {target} in {shown} -> {result}")
        else:
            print(f"Test {i}: FAILED  find {target} in {shown} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
