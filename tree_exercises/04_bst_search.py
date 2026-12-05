r"""
=== Exercise 04: Binary Search Tree - Search ===

WHAT IS A BINARY SEARCH TREE (BST)?
A BST is a tree with a special rule for EVERY node:
    - everything in its LEFT subtree is SMALLER
    - everything in its RIGHT subtree is BIGGER

            5
           / \
          3   8          3 < 5 < 8
         / \   \
        1   4   9        1 < 3 < 4,  and 8 < 9

That's why the inorder walk came out SORTED in the last exercise!

TASK:
Return True if `target` is in the BST, otherwise False.
Use the BST rule so you only go down ONE side at each node!

EXAMPLES (tree above):
target 4    ->  True       5 -> go left -> 3 -> go right -> 4  found!
target 9    ->  True       5 -> go right -> 8 -> go right -> 9  found!
target 6    ->  False      5 -> go right -> 8 -> go left -> None  not there
empty tree  ->  False

THIS IS BINARY SEARCH AGAIN!
Remember data_exercises/05_binary_search.py? Each step threw away HALF
the list. Here, each step throws away a whole SUBTREE.

HINT (you can use recursion OR a while loop - try both!):
- node is None             ->  False (fell off the tree, not found)
- target == node.value     ->  True
- target < node.value      ->  search the LEFT subtree only
- target > node.value      ->  search the RIGHT subtree only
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


def bst_search(root, target):
    """
    Check if target is in a binary search tree.

    Args:
        root: the root TreeNode of a BST (or None)
        target: the value to look for
    Returns:
        True if found, False if not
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


class CountingNode(TreeNode):
    """A TreeNode that counts how many times its value is looked at."""
    looks = 0

    def __getattribute__(self, name):
        if name == "value":
            CountingNode.looks += 1
        return object.__getattribute__(self, name)


def build_counting_tree(values):
    """Same as build_tree, but with CountingNodes."""
    nodes = [None if v is None else CountingNode(v) for v in values]
    kids = iter(nodes[1:])
    for node in nodes:
        if node is None:
            continue
        node.left = next(kids, None)
        node.right = next(kids, None)
    return nodes[0] if nodes else None


def run_tests():
    print("Testing bst_search()...")
    print("-" * 40)

    example = [5, 3, 8, 1, 4, None, 9]
    tests = [
        (example, 4, True),
        (example, 9, True),
        (example, 5, True),
        (example, 1, True),
        (example, 6, False),
        (example, 0, False),
        (example, 10, False),
        ([], 5, False),
    ]

    all_passed = True
    for i, (values, target, expected) in enumerate(tests, 1):
        try:
            result = bst_search(build_tree(values), target)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  search {target} -> {result}")
        else:
            print(f"Test {i}: FAILED  search {target} -> {result} (expected {expected})")
            all_passed = False

    # A perfect BST with 15 nodes: a smart search visits at most 4 nodes
    # (and checks each node's value at most 3 times), whatever the target.
    big = [8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15]
    big_tests = [(1, True), (15, True), (9, True), (6, True), (16, False)]
    for j, (target, expected) in enumerate(big_tests):
        test_num = len(tests) + 1 + j
        try:
            CountingNode.looks = 0
            found = bst_search(build_counting_tree(big), target)
            looks = CountingNode.looks
        except Exception as e:
            found, looks = f"ERROR: {type(e).__name__}: {e}", 999
        if found == expected and looks <= 12:
            print(f"Test {test_num}: PASSED  search {target} in a 15-node BST -> {found} "
                  f"(went down one side only)")
        elif found == expected:
            print(f"Test {test_num}: FAILED  search {target} -> {found}, but looked at too many nodes - "
                  f"use the BST rule to go down only ONE side!")
            all_passed = False
        else:
            print(f"Test {test_num}: FAILED  search {target} in a 15-node BST -> {found} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
