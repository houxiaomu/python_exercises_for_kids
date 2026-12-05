"""
=== Exercise 03: Delete a Node ===

TASK:
Remove the FIRST node that has `value`. Return the head afterwards.
If the value is not in the list, change nothing.

HOW TO SKIP OVER A NODE:
To remove [2], make the node BEFORE it point to the node AFTER it:

    before:   [1] -> [2] -> [3]
    after:    [1] ---------> [3]          ([2] is skipped, so it's gone!)

    In code:  prev.next = prev.next.next

So you need to stop on the node BEFORE the one you delete.

THE SPECIAL CASE:
What if the HEAD is the one to delete? There's no node before it!
Then the second node simply becomes the new head:  return head.next

EXAMPLES:
1 -> 2 -> 3,  delete 2     ->  1 -> 3
1 -> 2 -> 3,  delete 1     ->  2 -> 3      (deleting the head)
1 -> 2 -> 3,  delete 3     ->  1 -> 2      (deleting the last one)
1 -> 2 -> 3,  delete 9     ->  1 -> 2 -> 3 (not there)
1 -> 2 -> 1,  delete 1     ->  2 -> 1      (only the FIRST 1)
(empty),      delete 1     ->  (empty)

HINT:
1. If head is None, return None
2. If head.value == value, return head.next
3. Otherwise walk with `node`, and look AHEAD:
       while node.next is not None:
           if node.next.value == value:
               skip it, and return head
           node = node.next
4. Not found? return head
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def delete_value(head, value):
    """
    Remove the first node with this value.

    Returns:
        The head of the list after deleting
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
    print("Testing delete_value()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3], 2, [1, 3]),
        ([1, 2, 3], 1, [2, 3]),
        ([1, 2, 3], 3, [1, 2]),
        ([1, 2, 3], 9, [1, 2, 3]),
        ([1, 2, 1], 1, [2, 1]),
        ([], 1, []),
        ([5], 5, []),
        ([4, 4, 4], 4, [4, 4]),
    ]

    all_passed = True
    for i, (values, value, expected) in enumerate(tests, 1):
        try:
            result = to_python_list(delete_value(build_linked_list(values), value))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  delete {value} from {values} -> {result}")
        else:
            print(f"Test {i}: FAILED  delete {value} from {values} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
