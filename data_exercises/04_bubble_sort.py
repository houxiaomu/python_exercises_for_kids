"""
=== Exercise 04: Bubble Sort ===

TASK:
Sort a list of numbers from SMALLEST to BIGGEST.
Do NOT use sort() or sorted() - you are going to BUILD your own!

HOW BUBBLE SORT WORKS:
Walk through the list and look at each PAIR of neighbors.
If the left one is bigger than the right one, SWAP them.
After one full walk, the biggest number has "bubbled up" to the end!
Do more walks until the whole list is sorted.

Let's watch [5, 3, 4, 1]:

  Walk 1:  [5, 3, 4, 1]  5 > 3, swap  ->  [3, 5, 4, 1]
           [3, 5, 4, 1]  5 > 4, swap  ->  [3, 4, 5, 1]
           [3, 4, 5, 1]  5 > 1, swap  ->  [3, 4, 1, 5]   <- 5 is in place!
  Walk 2:  [3, 4, 1, 5]  3 < 4, ok
           [3, 4, 1, 5]  4 > 1, swap  ->  [3, 1, 4, 5]   <- 4 is in place!
  Walk 3:  [3, 1, 4, 5]  3 > 1, swap  ->  [1, 3, 4, 5]   <- done!

EXAMPLES:
[5, 3, 4, 1]        ->  [1, 3, 4, 5]
[1, 2, 3]           ->  [1, 2, 3]
[3, 2, 1]           ->  [1, 2, 3]
[4, 1, 4, 2]        ->  [1, 2, 4, 4]
[]                  ->  []

HINT:
- You need a loop INSIDE a loop:
  - The outer loop counts the walks (how many walks do you need?)
  - The inner loop goes through the neighbor pairs:
    numbers[j] and numbers[j + 1]
- Be careful: j + 1 must not go past the end of the list!
- Swap two items like this:
    numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

BONUS:
After each walk, one more number at the end is already in place.
Can you make the inner loop shorter each time?
"""


def bubble_sort(numbers):
    """
    Sort a list from smallest to biggest using bubble sort.

    Args:
        numbers: a list of numbers (can be empty)
    Returns:
        The sorted list
    """
    # YOUR CODE HERE
    # DO NOT use sort() or sorted()!

    return numbers


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing bubble_sort()...")
    print("-" * 40)

    tests = [
        ([5, 3, 4, 1], [1, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([4, 1, 4, 2], [1, 2, 4, 4]),
        ([], []),
        ([7], [7]),
        ([2, 1], [1, 2]),
        ([9, -1, 0, 5, -3, 8], [-3, -1, 0, 5, 8, 9]),
        ([6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6]),
    ]

    all_passed = True
    for i, (input_list, expected) in enumerate(tests, 1):
        result = bubble_sort(list(input_list))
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
