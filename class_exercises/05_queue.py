"""
=== Exercise 05: Build a Queue ===

WHAT IS A QUEUE?
Think of a line at the ice cream truck:
    - New people join at the BACK           (enqueue)
    - The person at the FRONT is served     (dequeue)

    front                    back
      [Amy] [Ben] [Cal]  <-  Dan joins
      ^
      served first

The FIRST one in is the FIRST one out.
(Programmers call this "FIFO": First In, First Out.)

A stack is the OPPOSITE: last in, first out.

TASK:
Write a Queue class. Store the items in a list: self.items
1. __init__()       ->  start with an empty list
2. enqueue(item)    ->  add item to the BACK
3. dequeue()        ->  remove the FRONT item and RETURN it
                        if the queue is empty, return None
4. peek()           ->  RETURN the front item WITHOUT removing it
                        if the queue is empty, return None
5. is_empty()       ->  return True if the queue has nothing in it
6. size()           ->  return how many items are in the queue

HINT:
- Let the START of the list (index 0) be the front
- list.append(x) adds to the back
- list.pop(0) removes and returns the FIRST item
"""


class Queue:
    def __init__(self):
        # YOUR CODE HERE
        pass

    def enqueue(self, item):
        # YOUR CODE HERE
        pass

    def dequeue(self):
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
    print("Testing Queue...")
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

    q = Queue()
    check("new queue is_empty()", lambda: q.is_empty(), True)
    check("new queue size()", lambda: q.size(), 0)
    check("dequeue() on empty queue", lambda: q.dequeue(), None)
    check("peek() on empty queue", lambda: q.peek(), None)

    check("enqueue Amy, Ben, Cal then size()",
          lambda: (q.enqueue("Amy"), q.enqueue("Ben"), q.enqueue("Cal"), q.size())[3], 3)
    check("peek()", lambda: q.peek(), "Amy")
    check("peek() does not remove", lambda: q.size(), 3)
    check("dequeue()", lambda: q.dequeue(), "Amy")
    check("dequeue()", lambda: q.dequeue(), "Ben")
    check("enqueue Dan then peek()", lambda: (q.enqueue("Dan"), q.peek())[1], "Cal")
    check("dequeue()", lambda: q.dequeue(), "Cal")
    check("dequeue()", lambda: q.dequeue(), "Dan")
    check("is_empty() at the end", lambda: q.is_empty(), True)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
