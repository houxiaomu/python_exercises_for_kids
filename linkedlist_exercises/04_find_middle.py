"""
=== Exercise 04: Find the Middle (Tortoise and Hare) ===

TASK:
Return the VALUE of the middle node of a linked list.
If there are two middle nodes (even length), return the SECOND one.
If the list is empty, return None.

EXAMPLES:
1 -> 2 -> 3 -> 4 -> 5        ->  3
1 -> 2 -> 3 -> 4             ->  3     (two middles: 2 and 3, take the second)
1 -> 2                       ->  2
7                            ->  7
(empty)                      ->  None

THE EASY WAY:
Count the length first, then walk half way. That's TWO walks.

THE CLEVER WAY - only ONE walk!
Send two runners down the list at the same time:
    - slow (the tortoise) moves 1 step at a time
    - fast (the hare)     moves 2 steps at a time
When the hare reaches the end, the tortoise is in the MIDDLE!

    1 -> 2 -> 3 -> 4 -> 5
    S                          F starts here too
         S    F
              S         F      F can't move 2 more  ->  stop. Middle = 3

HINT:
- slow = head, fast = head
- while fast is not None and fast.next is not None:
      slow = slow.next
      fast = fast.next.next
- The answer is slow.value
- Try the easy way first if you like, then the clever way!
"""


class Node:
    """One node of a linked list. You don't need to change this."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def find_middle(head):
    """
    Find the value of the middle node.

    Returns:
        The middle value (second middle if even length), or None if empty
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
    print("Testing find_middle()...")
    print("-" * 40)

    tests = [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 3, 4], 3),
        ([1, 2], 2),
        ([7], 7),
        ([], None),
        ([10, 20, 30, 40, 50, 60], 40),
        (["a", "b", "c"], "b"),
    ]

    all_passed = True
    for i, (values, expected) in enumerate(tests, 1):
        try:
            result = find_middle(build_linked_list(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {values} -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {values} -> {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
