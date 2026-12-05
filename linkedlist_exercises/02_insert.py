"""
=== Exercise 02: Add a Node (Front and Back) ===

So far you only READ linked lists. Now you will CHANGE them!

TASK:
Write TWO functions. Both return the head of the list after the change.

1. insert_at_head(head, value)
   Put a new node at the FRONT.

       before:  head -> [1] -> [2]
       after:   head -> [0] -> [1] -> [2]

   This one is EASY: make a new node whose next is the old head.
   The new node is the new head!

2. insert_at_tail(head, value)
   Put a new node at the END.

       before:  head -> [1] -> [2]
       after:   head -> [1] -> [2] -> [3]

   You have to WALK to the last node first (the one whose .next is None),
   then set its .next to the new node.

   Careful: if the list is EMPTY (head is None), there is no last node.
   The new node becomes the head!

EXAMPLES:
insert_at_head(1 -> 2, 0)      ->  0 -> 1 -> 2
insert_at_head(empty, 5)       ->  5
insert_at_tail(1 -> 2, 3)      ->  1 -> 2 -> 3
insert_at_tail(empty, 5)       ->  5

HINT for insert_at_tail:
- Walk with:  while node.next is not None:
  (notice: node.next, not node - you want to STOP ON the last node)
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def insert_at_head(head, value):
    """
    Add a new node at the front.

    Returns:
        The new head
    """
    # YOUR CODE HERE

    return head


def insert_at_tail(head, value):
    """
    Add a new node at the end.

    Returns:
        The head (it only changes if the list was empty)
    """
    # YOUR CODE HERE

    return head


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
    print("Testing insert_at_head() and insert_at_tail()...")
    print("-" * 40)

    tests = [
        (insert_at_head, [1, 2], 0, [0, 1, 2]),
        (insert_at_head, [], 5, [5]),
        (insert_at_head, [9], 8, [8, 9]),
        (insert_at_tail, [1, 2], 3, [1, 2, 3]),
        (insert_at_tail, [], 5, [5]),
        (insert_at_tail, [9], 10, [9, 10]),
        (insert_at_tail, [1, 2, 3, 4], 5, [1, 2, 3, 4, 5]),
    ]

    all_passed = True
    for i, (func, values, value, expected) in enumerate(tests, 1):
        try:
            result = to_python_list(func(build_linked_list(values), value))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        label = f"{func.__name__}({values}, {value})"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
            all_passed = False

    # Build a whole list using only insert_at_tail
    try:
        head = None
        for v in [10, 20, 30]:
            head = insert_at_tail(head, v)
        result = to_python_list(head)
    except Exception as e:
        result = f"ERROR: {type(e).__name__}: {e}"
    if result == [10, 20, 30]:
        print(f"Test {len(tests) + 1}: PASSED  build [10, 20, 30] with insert_at_tail -> {result}")
    else:
        print(f"Test {len(tests) + 1}: FAILED  build with insert_at_tail -> {result} (expected [10, 20, 30])")
        all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
