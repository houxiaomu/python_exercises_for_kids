"""
=== Exercise 0a: Talk to Your Program ===

LEVEL 3: REAL PROGRAMS!
Until now, the TESTS gave your functions their data. Now a PERSON will!
input() shows a question, waits for someone to type, and gives you
what they typed:

    name = input("What's your name? ")
    print("Hello, " + name)

TASK:
Write main() so it:
    1. asks  "What's your name? "
    2. asks  "How old are you? "
    3. prints  Hi Sam! Next year you will be 11.
       (with the real name and age + 1)

EXAMPLE (what you see on the screen - the person typed Sam and 10):
    What's your name? Sam
    How old are you? 10
    Hi Sam! Next year you will be 11.

THE BIG GOTCHA:
input() ALWAYS gives you TEXT, even if the person types a number.
    age = input("How old are you? ")     # age is "10", not 10
    age + 1                               # ERROR! can't add text and a number
    int(age) + 1                          # 11 - int() turns "10" into 10

HINT:
Two ways to build the last line:
    print("Hi " + name + "! Next year you will be " + str(age + 1) + ".")
    print(f"Hi {name}! Next year you will be {age + 1}.")
The second one is an f-string: anything inside { } gets filled in. Handy!

When all the tests pass, the program runs for real - try it yourself!
"""


def main():
    """Ask for a name and age, then say hi."""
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
        ("Sam, 10", ["Sam", "10"], ["What's your name?", "How old are you?",
                                    "Hi Sam! Next year you will be 11."]),
        ("Mia, 7", ["Mia", "7"], ["Hi Mia! Next year you will be 8."]),
        ("Grandpa, 99", ["Grandpa", "99"], ["Hi Grandpa! Next year you will be 100."]),
    ]

    all_passed = True
    for i, (label, answers, expected) in enumerate(tests, 1):
        screen, problem = run_program(main, answers)
        missing = find_in_order(screen, expected)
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
