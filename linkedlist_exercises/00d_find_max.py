"""
=== Exercise 0d: Find the Max in a Linked List ===

TASK:
Find the LARGEST value in a linked list.
If the list is empty, return None.

EXAMPLES:
3 -> 1 -> 4 -> 1 -> 5     ->  5
-5 -> -1 -> -10           ->  -1
7                         ->  7
(empty)                   ->  None

find_max AGAIN - on a brand new data structure!
    Python list   ->  for number in numbers
    Dictionary    ->  for name, score in scores.items()
    Linked list   ->  while node is not None ... node = node.next
The IDEA never changes: remember the biggest so far, update when you see bigger.

HINT:
- If head is None, return None right away
- Otherwise, start with largest = head.value
- Walk the list and update largest when you find something bigger
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def find_max(head):
    """
    Find the largest value in a linked list.

    Args:
        head: the first Node (or None)
    Returns:
        The largest value, or None if the list is empty
    """
    # YOUR CODE HERE
    largest = None

    return largest


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def run_tests():
    print("Testing find_max()...")
    print("-" * 40)

    tests = [
        ([3, 1, 4, 1, 5], 5),
        ([-5, -1, -10], -1),
        ([7], 7),
        ([], None),
        ([9, 2, 3], 9),
        ([1, 2, 3, 100], 100),
    ]

    all_passed = True
    for i, (values, expected) in enumerate(tests, 1):
        try:
            result = find_max(build_linked_list(values))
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
