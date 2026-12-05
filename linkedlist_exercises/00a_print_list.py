"""
=== Exercise 0a: Meet the Linked List ===

WHAT IS A LINKED LIST?
A Python list keeps everything in one row of boxes, numbered 0, 1, 2...
A LINKED LIST is different. It's like a TREASURE HUNT:
each clue (called a NODE) holds a value AND tells you where the next clue is.

    head
     |
     v
   +---+---+     +---+---+     +---+---+
   | 1 | *-+---> | 2 | *-+---> | 3 | / |
   +---+---+     +---+---+     +---+---+
   value next    value next    value next = None (the end!)

Each node is an object made from the Node class below:
    node.value  ->  the data in this node
    node.next   ->  the NEXT node (or None if this is the last one)

`head` is the FIRST node. If head is None, the list is empty.

There are NO index numbers! To reach the 3rd node you MUST walk:
    head  ->  head.next  ->  head.next.next

HOW TO WALK A LINKED LIST:
    node = head
    while node is not None:
        print(node.value)     # do something with this node
        node = node.next      # step to the next node

This loop is the most important thing in this whole section!

TASK:
Turn a linked list into a string like "1 -> 2 -> 3".
If the list is empty, return "empty".

EXAMPLES:
1 -> 2 -> 3     ->  "1 -> 2 -> 3"
7               ->  "7"
(empty)         ->  "empty"

HINT:
- Walk the list and collect each value into a normal Python list
  (use str(node.value) so they are all strings)
- " -> ".join(["1", "2", "3"])  ->  "1 -> 2 -> 3"
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def to_string(head):
    """
    Show a linked list as a string.

    Args:
        head: the first Node (or None for an empty list)
    Returns:
        A string like "1 -> 2 -> 3", or "empty"
    """
    # YOUR CODE HERE
    node = head

    return ""


# ============ TEST CODE (DO NOT MODIFY) ============
def build_linked_list(values):
    """Make a linked list from a Python list. Returns the head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def run_tests():
    print("Testing to_string()...")
    print("-" * 40)

    # You can also build a linked list by hand, like this:
    hand_made = Node(1, Node(2, Node(3)))

    tests = [
        (hand_made, "1 -> 2 -> 3"),
        (build_linked_list([7]), "7"),
        (None, "empty"),
        (build_linked_list([5, 10, 15, 20]), "5 -> 10 -> 15 -> 20"),
        (build_linked_list(["a", "b"]), "a -> b"),
    ]

    all_passed = True
    for i, (head, expected) in enumerate(tests, 1):
        try:
            result = to_string(head)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {result!r}")
        else:
            print(f"Test {i}: FAILED  {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
