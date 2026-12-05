"""
=== Exercise 06: Hot Potato Game (Use Your Queue!) ===

THE GAME:
Kids stand in a circle. The first kid holds a hot potato.
They pass it around the circle a certain number of times.
When the passing stops, whoever is HOLDING the potato is OUT.
The next kid starts again with the potato.
Keep going until only ONE kid is left - the winner!

TASK:
Given the kids' names (in circle order) and how many passes happen
each round, return the name of the WINNER.

HOW A QUEUE HELPS:
Put the kids in a queue. The kid at the FRONT holds the potato.
    - One pass  =  the front kid goes to the BACK of the queue
                   (dequeue, then enqueue them again)
    - After all the passes, the front kid is OUT (dequeue, don't put back)

EXAMPLE: names = ["A", "B", "C", "D"], passes = 1

    Start:              [A, B, C, D]     A holds the potato
    Round 1:  1 pass -> [B, C, D, A]     B is holding it -> B is out!
                        [C, D, A]
    Round 2:  1 pass -> [D, A, C]        D is out!
                        [A, C]
    Round 3:  1 pass -> [C, A]           C is out!
                        [A]
    Winner: A

MORE EXAMPLES:
["A", "B", "C"],            passes = 0   ->  "C"    (front kid is out right away)
["A", "B", "C", "D", "E"],  passes = 2   ->  "D"
["Solo"],                   passes = 5   ->  "Solo"

HINT:
- A Queue class is ready for you below
- Put every name in the queue first
- while the queue has MORE than 1 kid:
      do `passes` passes (a for loop!)
      then dequeue the kid who is out
- Return the last kid left
"""


class Queue:
    """A ready-to-use queue. You don't need to change this."""

    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.items:
            return self.items.pop(0)
        return None

    def size(self):
        return len(self.items)


def hot_potato(names, passes):
    """
    Play hot potato and find the winner.

    Args:
        names: a list of at least 1 name, in circle order
        passes: how many passes happen each round (0 or more)
    Returns:
        The name of the winner
    """
    # YOUR CODE HERE
    queue = Queue()

    return None


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing hot_potato()...")
    print("-" * 40)

    tests = [
        (["A", "B", "C", "D"], 1, "A"),
        (["A", "B", "C"], 0, "C"),
        (["A", "B", "C", "D", "E"], 2, "D"),
        (["Solo"], 5, "Solo"),
        (["Amy", "Ben", "Cal", "Dan", "Eva", "Fay"], 3, "Eva"),
        (["X", "Y"], 1, "X"),
        (["X", "Y"], 2, "Y"),
    ]

    all_passed = True
    for i, (names, passes, expected) in enumerate(tests, 1):
        try:
            result = hot_potato(list(names), passes)
        except Exception as e:
            result = f"ERROR: {type(e).__name__}: {e}"
        if result == expected:
            print(f"Test {i}: PASSED  {names}, {passes} passes -> {result!r}")
        else:
            print(f"Test {i}: FAILED  {names}, {passes} passes -> {result!r} (expected {expected!r})")
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
