r"""
=== Exercise 0b: Add Up a Tree ===

TASK:
Add up ALL the values in a tree.
An empty tree adds up to 0.

            5
           / \
          3   8
         / \   \
        1   4   9

EXAMPLES:
(the tree above)     ->  30      (5 + 3 + 8 + 1 + 4 + 9)
a single node 42     ->  42
None (empty tree)    ->  0

HINT:
It's ALMOST the same as 00a_count_nodes.py!
    count:  1          + left answer + right answer
    sum:    node.value + left answer + right answer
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


def tree_sum(root):
    """
    Add up all values in a tree.

    Args:
        root: the root TreeNode (or None)
    Returns:
        The total of all values
    """
    # YOUR CODE HERE

    return None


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
    print("Testing tree_sum()...")
    print("-" * 40)

    tests = [
        ("example tree", [5, 3, 8, 1, 4, None, 9], 30),
        ("single node", [42], 42),
        ("empty tree", [], 0),
        ("leaning left", [1, 2, None, 3, None, 4], 10),
        ("with negatives", [10, -5, 20, -8, 7, 15, 30], 69),
    ]

    all_passed = True
    for i, (label, values, expected) in enumerate(tests, 1):
        try:
            result = tree_sum(build_tree(values))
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
