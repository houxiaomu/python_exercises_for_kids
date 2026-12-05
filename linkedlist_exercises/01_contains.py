"""
=== Exercise 01: Is It in the Linked List? ===

TASK:
Return True if `target` is somewhere in the linked list, otherwise False.

EXAMPLES:
1 -> 2 -> 3,  target 2     ->  True
1 -> 2 -> 3,  target 9     ->  False
(empty),      target 1     ->  False

HINT:
- Walk the list
- As soon as node.value == target, you can return True right away
  (no need to look at the rest!)
- If you get to the end without finding it, return False
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def contains(head, target):
    """
    Check if target is in the linked list.

    Args:
        head: the first Node (or None)
        target: the value to look for
    Returns:
        True if found, False if not
    """
    # YOUR CODE HERE

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def run_tests():
    print("Testing contains()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], 2, True),
        ([1, 2, 3], 9, False),
        ([], 1, False),
        ([1, 2, 3], 1, True),
        ([1, 2, 3], 3, True),
        (["cat", "dog"], "dog", True),
        (["cat", "dog"], "cow", False),
    ]

    all_passed = True
    for i, (values, target, expected) in enumerate(tests, 1):
        try:
            result = contains(build_linked_list(values), target)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {target!r} in {values} -> {result}")
        else:
            print(f"Test {i}: FAILED  {target!r} in {values} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
