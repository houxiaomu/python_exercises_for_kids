"""
=== Exercise 0c: Add Up a Linked List ===

TASK:
Add up all the values in a linked list.
If the list is empty, return 0.

EXAMPLES:
1 -> 2 -> 3          ->  6
10                   ->  10
(empty)              ->  0
5 -> -2 -> 7         ->  10

HINT:
- Same walking loop as before
- This time, add node.value to a total at each step
- Compare with list_exercises/00c_sum_list.py -
  the idea is the SAME, only the way you walk is different!
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def total(head):
    """
    Add up all values in a linked list.

    Args:
        head: the first Node (or None)
    Returns:
        The total of all values
    """
    # YOUR CODE HERE
    result = 0

    return result


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def run_tests():
    print("Testing total()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], 6),
        ([10], 10),
        ([], 0),
        ([5, -2, 7], 10),
        ([100, 200, 300, 400], 1000),
    ]

    all_passed = True
    for i, (values, expected) in enumerate(tests, 1):
        try:
            result = total(build_linked_list(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {values} -> {result}")
        else:
            print(f"Test {i}: FAILED  {values} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
