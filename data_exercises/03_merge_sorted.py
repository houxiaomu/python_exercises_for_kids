"""
=== Exercise 03: Merge Two Sorted Lists ===

TASK:
You have two lists that are ALREADY sorted (small to big).
Combine them into ONE sorted list.
Do NOT use sort() or sorted()!

Imagine two lines of kids, each line already ordered by height.
You want to make one line, still ordered by height.
You only ever need to look at the FRONT kid of each line!

EXAMPLES:
[1, 3, 5],  [2, 4, 6]     ->  [1, 2, 3, 4, 5, 6]
[1, 2, 3],  [4, 5, 6]     ->  [1, 2, 3, 4, 5, 6]
[1, 5],     [2, 3, 4]     ->  [1, 2, 3, 4, 5]
[],         [1, 2]        ->  [1, 2]
[2, 2],     [2]           ->  [2, 2, 2]

HINT:
- Use TWO position markers (we call them "pointers"):
  i for list_a, and j for list_b. Both start at 0.
- While BOTH lists still have numbers left:
  - Compare list_a[i] and list_b[j]
  - Append the smaller one to the result
  - Move THAT pointer forward by 1
- When one list runs out, the other list may still have numbers.
  Add all the leftovers to the end!
"""


def merge_sorted(list_a, list_b):
    """
    Merge two sorted lists into one sorted list.

    Args:
        list_a: a sorted list of numbers (can be empty)
        list_b: a sorted list of numbers (can be empty)
    Returns:
        A new sorted list with all numbers from both lists
    """
    # YOUR CODE HERE
    # DO NOT use sort() or sorted()!
    result = []
    """
    i = 0
    j = 0
    for i in list_a:
        for j in list_b:
            if i > j:
                result.append(j)
                continue
            else:
                result.append(i)
                break

    return result
    """
    result = []
    i = 0
    j = 0



    if len(list_a) == 0 and len(list_b) == 0:
        return result
    while len(list_a) > 0 and len(list_b) > 0:
        if len(list_a) == i or len(list_b) == j:
            break
        if list_a[i] > list_b[j]:
            result.append(list_b[0])
            list_b.pop(0)
        else:
            result.append(list_a[0])
            list_a.pop(0)
    if len(list_a) != 0:
        for i in list_a:
            result.append(i)
    elif len(list_b) != 0:
        for j in list_b:
            result.append(j)
    return result
# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing merge_sorted()...")
    print("-" * 40)

    tests = [
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
        ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
        ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),
        ([1, 5], [2, 3, 4], [1, 2, 3, 4, 5]),
        ([], [1, 2], [1, 2]),
        ([1, 2], [], [1, 2]),
        ([], [], []),
        ([2, 2], [2], [2, 2, 2]),
        ([-3, 0, 10], [-5, 1], [-5, -3, 0, 1, 10]),
    ]

    all_passed = True
    for i, (list_a, list_b, expected) in enumerate(tests, 1):
        result = merge_sorted(list(list_a), list(list_b))
        if result == expected:
            print(f"Test {i}: PASSED  {list_a} + {list_b} -> {result}")
        else:
            print(f"Test {i}: FAILED  {list_a} + {list_b} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
