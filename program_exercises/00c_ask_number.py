"""
=== Exercise 0c: Don't Crash on Bad Typing ===

THE PROBLEM:
People type strange things. If your program does  int("abc")  it CRASHES:
    ValueError: invalid literal for int() with base 10: 'abc'

THE FIX: try / except
    try:
        number = int(text)          # TRY this...
    except ValueError:
        print("Oops!")              # ...and if it goes wrong, do this instead

No crash! The program carries on after the except part.

TASK:
Write ask_number(prompt). It asks with input(prompt) and:
    - if the answer is a whole number, RETURN it (as a number)
    - if not, print  That's not a whole number. Try again.
      and ask AGAIN - as many times as it takes!

EXAMPLE:
    ask_number("Pick a number: ")

    Pick a number: abc
    That's not a whole number. Try again.
    Pick a number: 4.5
    That's not a whole number. Try again.
    Pick a number: 7                       ->  returns 7

HINT:
    while True:
        text = input(prompt)
        try:
            return int(text)        # return jumps out of the loop AND the function
        except ValueError:
            ...

You'll use ask_number() in the next exercises, so make it good!
"""


def ask_number(prompt):
    """
    Keep asking until the person types a whole number.

    Args:
        prompt: the question to show, like "Pick a number: "
    Returns:
        The number the person typed (an int)
    """
    # YOUR CODE HERE

    return None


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
    print("Testing ask_number()...")
    print("-" * 40)

    oops = "That's not a whole number. Try again."
    tests = [
        ("types 7", ["7"], 7, 0),
        ("abc, 4.5, nothing, then 7", ["abc", "4.5", "", "7"], 7, 3),
        ("seven, then -12", ["seven", "-12"], -12, 1),
        ("spaces around it", [" 8 "], 8, 0),
        ("zero is a number too", ["zero", "0"], 0, 1),
    ]

    all_passed = True
    for i, (label, answers, expected, oops_count) in enumerate(tests, 1):
        got = []
        screen, problem = run_program(lambda: got.append(ask_number("Pick a number: ")), answers)
        missing = find_in_order(screen, ["Pick a number: "] + [oops] * oops_count)
        if problem is None and missing is None:
            if got != [expected]:
                problem = f"it returned {got[0]!r} (expected {expected!r})"
            elif screen.count(oops) != oops_count:
                problem = f"it said {oops!r} {screen.count(oops)} times (expected {oops_count})"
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
        print("Now YOU try it! Try typing something silly first.")
        print()
        n = ask_number("Type a whole number: ")
        print(f"Thanks! Double that is {n * 2}.")
