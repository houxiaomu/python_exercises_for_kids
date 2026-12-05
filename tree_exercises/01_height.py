r"""
=== Exercise 01: How Tall Is the Tree? ===

TASK:
Find the HEIGHT of a tree: how many nodes are on the LONGEST path
from the root down to a leaf.

            5              level 1
           / \
          3   8            level 2
         / \   \
        1   4   9          level 3    ->  height is 3

EXAMPLES:
(the tree above)          ->  3
a single node             ->  1
None (empty tree)         ->  0
1 - 2 - 3 - 4 (a chain)   ->  4

HINT:
- The height of a tree = 1 (this node) + the height of its TALLER subtree
- Ask the left subtree how tall it is, ask the right subtree how tall it is,
  then take the bigger one (you may use max() here!)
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


def height(root):
    """
    Find the height of a tree.

    Args:
        root: the root TreeNode (or None)
    Returns:
        The number of nodes on the longest root-to-leaf path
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
    print("Testing height()...")
    print("-" * 40)

    tests = [
        ("example tree", [5, 3, 8, 1, 4, None, 9], 3),
        ("single node", [7], 1),
        ("empty tree", [], 0),
        ("chain to the left", [1, 2, None, 3, None, 4], 4),
        ("full tree", [10, -5, 20, -8, 7, 15, 30], 3),
        ("only a right child", [1, None, 2], 2),
        ("one long branch", [1, 2, 3, None, None, 4, None, 5], 4),
    ]

    all_passed = True
    for i, (label, values, expected) in enumerate(tests, 1):
        try:
            result = height(build_tree(values))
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
