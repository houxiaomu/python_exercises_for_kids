"""
=== Exercise 05: Reverse a Linked List (Challenge!) ===

TASK:
Reverse a linked list by turning every arrow around.
Return the NEW head (which was the old last node).
Do NOT make new nodes and do NOT use a Python list - just change the .next arrows!

    before:   [1] -> [2] -> [3] -> None
    after:    None <- [1] <- [2] <- [3]
                                     ^ new head

EXAMPLES:
1 -> 2 -> 3      ->  3 -> 2 -> 1
1 -> 2           ->  2 -> 1
7                ->  7
(empty)          ->  (empty)

THE TRICK: use THREE variables
    prev  = the part you have already reversed (starts as None)
    node  = the node you are working on        (starts as head)
    nxt   = the rest of the list - save it BEFORE you change node.next,
            or you will lose it forever!

Each step:
    nxt = node.next          # 1. remember the rest
    node.next = prev         # 2. turn the arrow around
    prev = node              # 3. move prev forward
    node = nxt               # 4. move node forward

Let's watch 1 -> 2 -> 3:
    start:    prev=None   node=1
    step 1:   None <- 1      prev=1   node=2
    step 2:   None <- 1 <- 2      prev=2   node=3
    step 3:   None <- 1 <- 2 <- 3      prev=3   node=None  ->  stop!
    The new head is prev!

TIP: Draw it on paper! Boxes and arrows make this MUCH easier.
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def reverse(head):
    """
    Reverse a linked list.

    Returns:
        The new head
    """
    # YOUR CODE HERE
    prev = None
    node = head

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
    print("Testing reverse()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2], [2, 1]),
        ([7], [7]),
        ([], []),
        ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1]),
        (["a", "b", "c"], ["c", "b", "a"]),
    ]

    all_passed = True
    for i, (values, expected) in enumerate(tests, 1):
        try:
            head = build_linked_list(values)
            original_nodes = []
            node = head
            while node is not None:
                original_nodes.append(node)
                node = node.next
            new_head = reverse(head)
            result = to_python_list(new_head)
            # Check that the SAME nodes were reused (no new nodes made)
            same_nodes = (new_head is None and not original_nodes) or \
                         (bool(original_nodes) and new_head is original_nodes[-1])
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
            same_nodes = False
        if result == expected and same_nodes:
            print(f"Test {i}: PASSED  {values} -> {result}")
        elif result == expected:
            print(f"Test {i}: FAILED  {values} -> {result} (right order, but please reuse the old nodes!)")
            all_passed = False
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
