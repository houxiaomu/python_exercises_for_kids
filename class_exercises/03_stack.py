"""
=== Exercise 03: Build a Stack ===

WHAT IS A STACK?
Think of a stack of plates:
    - You put a new plate on the TOP           (push)
    - You take a plate off the TOP             (pop)
    - You can only reach the TOP plate!

        push 1     push 2     push 3     pop -> 3    pop -> 2
                              | 3 |
                   | 2 |      | 2 |      | 2 |
        | 1 |      | 1 |      | 1 |      | 1 |       | 1 |

The LAST thing in is the FIRST thing out.
(Programmers call this "LIFO": Last In, First Out.)

Real uses: the "Undo" button, the "Back" button in a web browser.

TASK:
Write a Stack class. Store the items in a list: self.items
1. __init__()     ->  start with an empty list
2. push(item)     ->  put item on the top
3. pop()          ->  take the top item off and RETURN it
                      if the stack is empty, return None
4. peek()         ->  RETURN the top item WITHOUT taking it off
                      if the stack is empty, return None
5. is_empty()     ->  return True if there is nothing in the stack
6. size()         ->  return how many items are in the stack

HINT:
- Let the END of the list be the top of the stack
- list.append(x) adds to the end, list.pop() removes from the end
- The last item of a list is  self.items[-1]
"""


class Stack:
    def __init__(self):
        # YOUR CODE HERE
        pass

    def push(self, item):
        # YOUR CODE HERE
        pass

    def pop(self):
        # YOUR CODE HERE
        pass

    def peek(self):
        # YOUR CODE HERE
        pass

    def is_empty(self):
        # YOUR CODE HERE
        pass

    def size(self):
        # YOUR CODE HERE
        pass


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing Stack...")
    print("-" * 40)

    all_passed = True
    test_num = 0

    def check(label, get_result, expected):
        nonlocal all_passed, test_num
        test_num += 1
        try:
            result = get_result()
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {test_num}: PASSED  {label} -> {result!r}")
        else:
            print(f"Test {test_num}: FAILED  {label} -> {result!r} (expected {expected!r})")
            all_passed = False

    s = Stack()
    check("new stack is_empty()", lambda: s.is_empty(), True)
    check("new stack size()", lambda: s.size(), 0)
    check("pop() on empty stack", lambda: s.pop(), None)
    check("peek() on empty stack", lambda: s.peek(), None)

    check("push 1, 2, 3 then size()", lambda: (s.push(1), s.push(2), s.push(3), s.size())[3], 3)
    check("is_empty()", lambda: s.is_empty(), False)
    check("peek()", lambda: s.peek(), 3)
    check("peek() does not remove", lambda: s.size(), 3)
    check("pop()", lambda: s.pop(), 3)
    check("pop()", lambda: s.pop(), 2)
    check("size() after 2 pops", lambda: s.size(), 1)
    check("push 'x' then pop()", lambda: (s.push("x"), s.pop())[1], "x")
    check("pop() last item", lambda: s.pop(), 1)
    check("is_empty() at the end", lambda: s.is_empty(), True)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
