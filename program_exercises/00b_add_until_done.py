"""
=== Exercise 0b: Keep Asking Until "done" ===

TASK:
Write main() so it keeps asking for numbers until the person types done.
Then it prints the total and the biggest number:

    Number (or done): 5
    Number (or done): 10
    Number (or done): done
    Total: 15
    Biggest: 10

If the person types done straight away, just print  Total: 0
(and no "Biggest" line - there's nothing to compare!)

YOU DON'T KNOW HOW MANY TIMES TO LOOP!
A for loop needs to know how many times to go round. Here, only the person
knows. So use a while loop that runs "forever", and break out of it:

    while True:
        text = input("Number (or done): ")
        if text == "done":
            break                # jumps out of the loop
        ...use int(text)...

HINT:
- Keep a running total (like data_exercises/00d_running_total.py)
- Find the biggest as the numbers come in (list_exercises/00a_find_max.py!)
  Careful: if every number is negative, the biggest is NOT 0!
  Tip: remember the first number as the biggest, or use biggest = None
"""


def main():
    """Add up numbers until the person types done."""
    # YOUR CODE HERE
    pass


# ============ TEST CODE (DO NOT MODIFY) ============
import builtins
import contextlib
import io


class OutOfAnswers(BaseException):
    pass


class TooMuchOutput(BaseException):
    pass


class Screen(io.StringIO):
    """Everything the program shows. Stops programs that never end."""

    def write(self, text):
        if self.tell() > 20000:
            raise TooMuchOutput()
        return super().write(text)


def run_program(program, answers):
    """
    Run program() as if someone typed `answers`, one for each input().
    Returns (screen, problem): what was on the screen, and what went wrong (or None).
    """
    answers = list(answers)
    screen = Screen()
    real_input = builtins.input

    def fake_input(prompt=""):
        screen.write(str(prompt))
        if not answers:
            raise OutOfAnswers()
        answer = answers.pop(0)
        screen.write(answer + "\n")
        return answer

    problem = None
    builtins.input = fake_input
    try:
        with contextlib.redirect_stdout(screen):
            program()
    except OutOfAnswers:
        problem = "it kept asking for more after all the answers were typed"
    except TooMuchOutput:
        problem = "it printed too much - is there a loop that never stops?"
    except Exception as e:
        problem = f"ERROR: {type(e).__name__}: {e}"
    finally:
        builtins.input = real_input
    if problem is None and answers:
        problem = f"it stopped before all the answers were typed (left over: {answers})"
    return screen.getvalue(), problem


def find_in_order(screen, lines):
    """Return the first expected line that is missing (in this order), or None."""
    position = 0
    for line in lines:
        found = screen.find(line, position)
        if found == -1:
            return line
        position = found + len(line)
    return None


def report(i, label, screen, problem, missing):
    """Print PASSED or FAILED for one test. Returns True if it passed."""
    if problem is None and missing is None:
        print(f"Test {i}: PASSED  {label}")
        return True
    print(f"Test {i}: FAILED  {label}")
    if problem:
        print(f"         Problem: {problem}")
    else:
        print(f"         Expected to see: {missing!r}")
    print("         The screen showed:")
    for line in screen.splitlines()[-25:]:
        print("         | " + line)
    return False


def run_tests():
    print("Testing main()...")
    print("-" * 40)

    tests = [
        ("5, 10, done", ["5", "10", "done"], ["Total: 15", "Biggest: 10"]),
        ("three numbers", ["4", "9", "2", "done"], ["Total: 15", "Biggest: 9"]),
        ("all negative", ["-3", "-8", "done"], ["Total: -11", "Biggest: -3"]),
        ("just one", ["42", "done"], ["Total: 42", "Biggest: 42"]),
        ("done straight away", ["done"], ["Total: 0"]),
    ]

    all_passed = True
    for i, (label, answers, expected) in enumerate(tests, 1):
        screen, problem = run_program(main, answers)
        missing = find_in_order(screen, expected)
        if problem is None and missing is None and answers == ["done"] and "Biggest" in screen:
            missing = "(no Biggest line when there are no numbers)"
        if not report(i, label, screen, problem, missing):
            all_passed = False

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    if run_tests():
        print()
        print("Now YOU try it! Click in the box below to type.")
        print()
        main()
