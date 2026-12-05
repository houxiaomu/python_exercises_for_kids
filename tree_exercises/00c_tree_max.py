r"""
=== Exercise 0c: Find the Max in a Tree (The Last find_max!) ===

TASK:
Find the LARGEST value in a tree.
If the tree is empty, return None.

          2
         / \
       50   3
       /
      1

EXAMPLES:
(the tree above)     ->  50     (it can be ANYWHERE - not just at the top!)
a single node 7      ->  7
None (empty tree)    ->  None

THE find_max JOURNEY:
    Python list  ->  loop over items
    Dictionary   ->  loop over .items()
    Table        ->  loop over rows
    Linked list  ->  walk with node = node.next
    Recursion    ->  the bigger of: the first one, or the max of the rest
    Tree         ->  the biggest of: this node, max of the LEFT, max of the RIGHT

Same idea every time - you just learned to walk new shapes of data!

HINT:
- Base case: node is None -> return None
- Get left_max and right_max with recursion
- Start with best = node.value
- If left_max is not None and it's bigger, update best. Same for right_max.
  (Be careful! You can't compare a number with None.)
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


def tree_max(root):
    """
    Find the largest value in a tree.

    Args:
        root: the root TreeNode (or None)
    Returns:
        The largest value, or None if the tree is empty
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
    print("Testing tree_max()...")
    print("-" * 40)

    tests = [
        ("max on the left", [2, 50, 3, 1], 50),
        ("example tree", [5, 3, 8, 1, 4, None, 9], 9),
        ("single node", [7], 7),
        ("empty tree", [], None),
        ("all negative", [-10, -20, -3], -3),
        ("max at the root", [100, 50, 60, 1, 2], 100),
        ("max deep down", [1, 2, None, 3, None, 4], 4),
    ]

    all_passed = True
    for i, (label, values, expected) in enumerate(tests, 1):
        try:
            result = tree_max(build_tree(values))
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
