"""
=== Exercise 04: Balanced Brackets (Use Your Stack!) ===

TASK:
Check if the brackets in a piece of text are BALANCED.
There are 3 kinds:  ( )   [ ]   { }

Balanced means:
    - every opening bracket has a matching closing bracket
    - they close in the right ORDER
Ignore every other character.

EXAMPLES:
"(a + b)"          ->  True
"[1, 2, (3)]"      ->  True
"{[()]}"           ->  True
"(]"               ->  False     wrong kind
"(()"              ->  False     one ( never closed
"())"              ->  False     a ) with nothing to close
"([)]"             ->  False     wrong order
""                 ->  True      nothing to check

WHY A STACK?
The bracket you opened LAST must be closed FIRST. That's exactly a stack!

Let's check "{[()]}":
    {   opening  ->  push        stack: {
    [   opening  ->  push        stack: { [
    (   opening  ->  push        stack: { [ (
    )   closing  ->  pop gives (, matches!     stack: { [
    ]   closing  ->  pop gives [, matches!     stack: {
    }   closing  ->  pop gives {, matches!     stack: (empty)
    End: stack is empty  ->  True

HINT:
- A Stack class is ready for you below (it's like the one you built!)
- This dictionary tells you which opening bracket each closing one needs:
      pairs = {")": "(", "]": "[", "}": "{"}
- For a closing bracket, it's NOT balanced if:
      the stack is empty, OR the popped bracket doesn't match
- At the END, the stack must be empty too!
"""


class Stack:
    """A ready-to-use stack. You don't need to change this."""

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0


def is_balanced(text):
    """
    Check if all brackets in the text are balanced.

    Args:
        text: a string
    Returns:
        True if balanced, False if not
    """
    # YOUR CODE HERE
    stack = Stack()
    pairs = {")": "(", "]": "[", "}": "{"}

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing is_balanced()...")
    print("-" * 40)

    tests = [
        ("(a + b)", True),
        ("[1, 2, (3)]", True),
        ("{[()]}", True),
        ("(]", False),
        ("(()", False),
        ("())", False),
        ("([)]", False),
        ("", True),
        ("no brackets here", True),
        ("{a: [1, (2 + 3)], b: (4)}", True),
        ("}", False),
        ("((((((()))))))", True),
    ]

    all_passed = True
    for i, (text, expected) in enumerate(tests, 1):
        try:
            result = is_balanced(text)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {text!r} -> {result}")
        else:
            print(f"Test {i}: FAILED  {text!r} -> {result} (expected {expected})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
