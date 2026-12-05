r"""
=== Exercise 06: Level by Level (Challenge!) ===

TASK:
Visit the tree LEVEL BY LEVEL, from top to bottom, left to right.
Return a list of levels, where each level is a list of values.

            5              level 1:  [5]
           / \
          3   8            level 2:  [3, 8]
         / \   \
        1   4   9          level 3:  [1, 4, 9]

    ->  [[5], [3, 8], [1, 4, 9]]

EXAMPLES:
(the tree above)     ->  [[5], [3, 8], [1, 4, 9]]
a single node 7      ->  [[7]]
None (empty tree)    ->  []

WHY THIS IS DIFFERENT:
Pre/in/postorder go DEEP first (down one branch, then back up).
Level order goes WIDE first. Recursion doesn't fit well here...
but a QUEUE does! (Remember class_exercises/05_queue.py?)

THE PLAN:
    current = [root]                  # all the nodes on this level
    while current is not empty:
        - write down the values of every node in current
        - build next_level: the children (left, then right) of every
          node in current, skipping any None
        - current = next_level

Each time around the loop handles ONE whole level.
"""


class TreeNode:
    """One node of a binary tree. You don't need to change this."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def show_tree(node, level=0):
    """Print a tree sideways: the root is on the left, right children on top."""
    if node is None:
        return
    show_tree(node.right, level + 1)
    print("    " * level + str(node.value))
    show_tree(node.left, level + 1)


def level_order(root):
    """
    List the tree's values level by level.

    Args:
        root: the root TreeNode (or None)
    Returns:
        A list of levels, each a list of values (left to right)
    """
    # YOUR CODE HERE
    levels = []

    return levels


# ============ TEST CODE (DO NOT MODIFY) ============
def build_tree(values):
    """Build a tree from a list in level order (None = no node there)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def run_tests():
    print("Testing level_order()...")
    print("-" * 40)

    tests = [
        ("example tree", [5, 3, 8, 1, 4, None, 9], [[5], [3, 8], [1, 4, 9]]),
        ("single node", [7], [[7]]),
        ("empty tree", [], []),
        ("full tree", [10, -5, 20, -8, 7, 15, 30], [[10], [-5, 20], [-8, 7, 15, 30]]),
        ("chain", [1, 2, None, 3, None, 4], [[1], [2], [3], [4]]),
        ("gaps", [1, 2, 3, None, 4, 5], [[1], [2, 3], [4, 5]]),
    ]

    all_passed = True
    for i, (label, values, expected) in enumerate(tests, 1):
        try:
            result = level_order(build_tree(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label} -> {result}")
        else:
            print(f"Test {i}: FAILED  {label} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
