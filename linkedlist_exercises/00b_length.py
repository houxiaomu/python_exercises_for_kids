"""
=== Exercise 0b: Length of a Linked List ===

TASK:
Count how many nodes are in a linked list.
You can't use len() - a linked list doesn't know its own length.
You have to WALK it and count!

EXAMPLES:
1 -> 2 -> 3          ->  3
42                   ->  1
(empty)              ->  0

HINT:
- Remember the walking loop from 00a:
      node = head
      while node is not None:
          ...
          node = node.next
- Keep a counter, add 1 for every node you visit
- This is like string_exercises/00a_string_length.py!
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def length(head):
    """
    Count the nodes in a linked list.

    Args:
        head: the first Node (or None)
    Returns:
        The number of nodes
    """
    # YOUR CODE HERE
    count = 0

    return count


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def run_tests():
    print("Testing length()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], 3),
        ([42], 1),
        ([], 0),
        ([5, 5, 5, 5, 5], 5),
        (list(range(100)), 100),
    ]

    all_passed = True
    for i, (values, expected) in enumerate(tests, 1):
        shown = values if len(values) <= 10 else "[0, 1, ..., 99]"
        try:
            result = length(build_linked_list(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {shown} -> {result}")
        else:
            print(f"Test {i}: FAILED  {shown} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
