r"""
=== Exercise 05: Binary Search Tree - Insert ===

TASK:
Add a new value to a binary search tree, keeping the BST rule
(smaller on the left, bigger on the right). Return the root.
If the value is already in the tree, change nothing.

HOW TO FIND THE RIGHT SPOT:
Walk down exactly like bst_search. When you fall off the tree (reach None),
THAT is where the new node goes!

Insert 6 into this tree:
            5                              5
           / \                            / \
          3   8         6 > 5, go right   3   8
         / \   \        6 < 8, go left   / \ / \
        1   4   9       empty -> put it  1  4 6  9
                        here!

EXAMPLES:
insert 6 into the tree above     ->  6 becomes the LEFT child of 8
insert 2 into the tree above     ->  2 becomes the RIGHT child of 1
insert 7 into an empty tree      ->  a tree with just 7

THE RECURSIVE TRICK:
bst_insert always RETURNS the root of the (sub)tree it was given:
    def bst_insert(node, value):
        if node is None:
            return TreeNode(value)          # the new node IS the subtree now
        if value < node.value:
            node.left = bst_insert(node.left, value)
        elif ...                            # what about the right side?
        return node

The line  node.left = bst_insert(node.left, value)  is the magic:
if node.left was None, it now becomes the brand new node!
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


def bst_insert(root, value):
    """
    Insert a value into a binary search tree.

    Args:
        root: the root TreeNode of a BST (or None)
        value: the value to add
    Returns:
        The root of the tree
    """
    # YOUR CODE HERE

    return root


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


def to_tuple(node):
    """Describe a tree's exact shape as (value, left, right)."""
    if node is None:
        return None
    return (node.value, to_tuple(node.left), to_tuple(node.right))


def run_tests():
    print("Testing bst_insert()...")
    print("-" * 40)

    example = [5, 3, 8, 1, 4, None, 9]
    L = lambda v: (v, None, None)  # a leaf

    tests = [
        ("insert 6", example, [6],
         (5, (3, L(1), L(4)), (8, L(6), L(9)))),
        ("insert 2", example, [2],
         (5, (3, (1, None, L(2)), L(4)), (8, None, L(9)))),
        ("insert 4 (already there)", example, [4],
         (5, (3, L(1), L(4)), (8, None, L(9)))),
        ("insert 7 into empty", [], [7],
         L(7)),
        ("build 5, 3, 8, 1, 4, 9 from empty", [], [5, 3, 8, 1, 4, 9],
         (5, (3, L(1), L(4)), (8, None, L(9)))),
        ("build 1, 2, 3, 4 from empty", [], [1, 2, 3, 4],
         (1, None, (2, None, (3, None, L(4))))),
        ("insert 0 and 10", example, [0, 10],
         (5, (3, (1, L(0), None), L(4)), (8, None, (9, None, L(10))))),
    ]

    all_passed = True
    for i, (label, start, inserts, expected) in enumerate(tests, 1):
        try:
            root = build_tree(start)
            for v in inserts:
                root = bst_insert(root, v)
            result = to_tuple(root)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {label}")
        else:
            print(f"Test {i}: FAILED  {label}")
            print(f"         got      {result}")
            print(f"         expected {expected}")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
        print()
        print("Here's a tree you built with bst_insert (tilt your head left):")
        root = None
        for v in [50, 30, 70, 20, 40, 60, 80]:
            root = bst_insert(root, v)
        show_tree(root)
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
