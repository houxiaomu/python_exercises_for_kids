r"""
=== Exercise 0a: Meet the Tree - Count the Nodes ===

WHAT IS A TREE?
A linked list node points to ONE next node.
A TREE node can point to TWO: a LEFT child and a RIGHT child.

            5            <- the top node is called the ROOT
           / \
          3   8
         / \   \
        1   4   9        <- nodes with no children are called LEAVES

Each node is a TreeNode (see the class below):
    node.value  ->  the data
    node.left   ->  the left child  (or None)
    node.right  ->  the right child (or None)

(Yes, computer science trees grow upside down!)

THE MAGIC OF TREES + RECURSION:
The left child is the root of a smaller tree (a "subtree").
So is the right child. So almost every tree problem looks like this:

    def solve(node):
        if node is None:              # base case: an empty tree
            return ...
        left_answer  = solve(node.left)     # trust recursion for the left!
        right_answer = solve(node.right)    # trust recursion for the right!
        return ... combine node.value, left_answer and right_answer ...

TASK:
Count how many nodes are in the tree.

EXAMPLES:
(the tree above)     ->  6
a single node        ->  1
None (empty tree)    ->  0

HINT:
    nodes in this tree  =  1 (this node)
                         + nodes in the left subtree
                         + nodes in the right subtree

TIP:
Use show_tree(root) to print a tree sideways (tilt your head to the left!).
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


def count_nodes(root):
    """
    Count the nodes in a tree.

    Args:
        root: the root TreeNode (or None)
    Returns:
        The number of nodes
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
    print("Here is the example tree, printed with show_tree():")
    print()
    show_tree(build_tree([5, 3, 8, 1, 4, None, 9]))
    print()
    print("Testing count_nodes()...")
    print("-" * 40)

    # You can also build a tree by hand, like this:
    hand_made = TreeNode(5,
                         TreeNode(3, TreeNode(1), TreeNode(4)),
                         TreeNode(8, None, TreeNode(9)))

    tests = [
        ("example tree", hand_made, 6),
        ("single node", TreeNode(42), 1),
        ("empty tree", None, 0),
        ("leaning left", build_tree([1, 2, None, 3, None, 4]), 4),
        ("full tree", build_tree([10, -5, 20, -8, 7, 15, 30]), 7),
    ]

    all_passed = True
    for i, (label, root, expected) in enumerate(tests, 1):
        try:
            result = count_nodes(root)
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
