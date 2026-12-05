r"""
=== Exercise 03: Three Ways to Walk a Tree ===

A list has one order: first to last.
A tree has no single "right" order, so there are a few standard ways to visit
every node. They differ in WHEN you visit the node itself:

    PREORDER:   node FIRST,   then left,   then right
    INORDER:    left,   then node IN THE MIDDLE,   then right
    POSTORDER:  left,   then right,   then node LAST

            5
           / \
          3   8
         / \   \
        1   4   9

    preorder   ->  [5, 3, 1, 4, 8, 9]
    inorder    ->  [1, 3, 4, 5, 8, 9]      <- sorted! (more about that next time)
    postorder  ->  [1, 4, 3, 9, 8, 5]

TASK:
Write all three functions. Each one returns a LIST of values.
An empty tree gives [].

HINT:
Each one is just 3 lines after the base case! For preorder:
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)
Now move [node.value] to the right place for the other two.

(Yes, the hint basically gives you preorder. Make sure you understand WHY
it works before you write the other two!)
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


def preorder(root):
    """Visit: node, left, right."""
    # YOUR CODE HERE

    return []


def inorder(root):
    """Visit: left, node, right."""
    # YOUR CODE HERE

    return []


def postorder(root):
    """Visit: left, right, node."""
    # YOUR CODE HERE

    return []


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
    print("Testing preorder(), inorder() and postorder()...")
    print("-" * 40)

    example = [5, 3, 8, 1, 4, None, 9]
    full = [10, -5, 20, -8, 7, 15, 30]
    chain = [1, 2, None, 3, None, 4]

    tests = [
        (preorder, "example", example, [5, 3, 1, 4, 8, 9]),
        (inorder, "example", example, [1, 3, 4, 5, 8, 9]),
        (postorder, "example", example, [1, 4, 3, 9, 8, 5]),
        (preorder, "full", full, [10, -5, -8, 7, 20, 15, 30]),
        (inorder, "full", full, [-8, -5, 7, 10, 15, 20, 30]),
        (postorder, "full", full, [-8, 7, -5, 15, 30, 20, 10]),
        (preorder, "chain", chain, [1, 2, 3, 4]),
        (inorder, "chain", chain, [4, 3, 2, 1]),
        (postorder, "chain", chain, [4, 3, 2, 1]),
        (preorder, "single", [7], [7]),
        (inorder, "empty", [], []),
        (postorder, "empty", [], []),
    ]

    all_passed = True
    for i, (func, label, values, expected) in enumerate(tests, 1):
        try:
            result = func(build_tree(values))
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        name = f"{func.__name__}({label})"
        if result == expected:
            print(f"Test {i}: PASSED  {name} -> {result}")
        else:
            print(f"Test {i}: FAILED  {name} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
