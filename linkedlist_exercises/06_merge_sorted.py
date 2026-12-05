"""
=== Exercise 06: Merge Two Sorted Linked Lists (Challenge!) ===

TASK:
Two linked lists are ALREADY sorted (small to big).
Join them into ONE sorted linked list and return its head.
Re-use the existing nodes - just change their .next arrows.

EXAMPLES:
1 -> 3 -> 5   and   2 -> 4 -> 6     ->  1 -> 2 -> 3 -> 4 -> 5 -> 6
1 -> 2        and   (empty)         ->  1 -> 2
(empty)       and   (empty)         ->  (empty)

YOU HAVE DONE THIS BEFORE!
data_exercises/03_merge_sorted.py merged two Python lists with two pointers.
Same idea here: always look at the FRONT node of each list,
and take the smaller one.

THE DUMMY NODE TRICK:
Starting the new list is awkward (which node is the head?).
So make a fake starting node first, and build after it:

    dummy = Node(0)        # a fake node - not part of the answer
    tail = dummy           # tail = the last node of the new list so far

    ... each step: attach the smaller front node to tail.next,
                   then move tail forward, and move that list forward ...

    return dummy.next      # the REAL head is right after the fake one

HINT:
- while a is not None and b is not None:
      if a.value <= b.value:  attach a, then a = a.next
      else:                   attach b, then b = b.next
      tail = tail.next
- When one list runs out, attach the WHOLE rest of the other list
  in one go: tail.next = a (or b). No loop needed for that!
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def merge_sorted(a, b):
    """
    Merge two sorted linked lists.

    Args:
        a: head of the first sorted linked list (or None)
        b: head of the second sorted linked list (or None)
    Returns:
        The head of the merged sorted linked list
    """
    # YOUR CODE HERE
    dummy = Node(0)
    tail = dummy

    return dummy.next


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_python_list(head):
    """Turn a linked list back into a Python list (stops after 1000 nodes)."""
    values = []
    node = head
    while node is not None and len(values) < 1000:
        values.append(node.value)
        node = node.next
    return values


def run_tests():
    print("Testing merge_sorted()...")
    print("-" * 40)

    tests = [
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
        ([1, 2], [], [1, 2]),
        ([], [1, 2], [1, 2]),
        ([], [], []),
        ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
        ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),
        ([1, 1, 2], [1, 3], [1, 1, 1, 2, 3]),
        ([-5, 0, 10], [-3, 20], [-5, -3, 0, 10, 20]),
    ]

    all_passed = True
    for i, (a, b, expected) in enumerate(tests, 1):
        try:
            result = to_python_list(merge_sorted(build_linked_list(a), build_linked_list(b)))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {a} + {b} -> {result}")
        else:
            print(f"Test {i}: FAILED  {a} + {b} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
