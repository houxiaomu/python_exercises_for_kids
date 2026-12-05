r"""
=== Exercise 02: Count the Leaves ===

TASK:
Count the LEAVES of a tree.
A leaf is a node with NO children (both left and right are None).

            5
           / \
          3   8
         / \   \
        1   4   9          <- 1, 4 and 9 are leaves

EXAMPLES:
(the tree above)     ->  3
a single node        ->  1      (the root has no children, so it's a leaf!)
None (empty tree)    ->  0

HINT:
This needs TWO checks before the recursion:
    1. node is None                              ->  0 leaves
    2. node.left is None and node.right is None  ->  this IS a leaf: 1
    3. otherwise: leaves on the left + leaves on the right
       (this node is not a leaf, so don't count it!)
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


def count_leaves(root):
    """
    Count the leaf nodes in a tree.

    Args:
        root: the root TreeNode (or None)
    Returns:
        The number of leaves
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
    print("Testing count_leaves()...")
    print("-" * 40)

    tests = [
        ("example tree", [5, 3, 8, 1, 4, None, 9], 3),
        ("single node", [7], 1),
        ("empty tree", [], 0),
        ("chain", [1, 2, None, 3, None, 4], 1),
        ("full tree", [10, -5, 20, -8, 7, 15, 30], 4),
        ("root with 2 children", [1, 2, 3], 2),
    ]

    all_passed = True
    for i, (label, values, expected) in enumerate(tests, 1):
        try:
            result = count_leaves(build_tree(values))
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
