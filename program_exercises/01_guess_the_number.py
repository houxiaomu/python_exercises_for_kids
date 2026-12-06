"""
=== Exercise 01: Guess the Number ===

TASK:
Make a real game! The computer picks a secret number from 1 to 100.
The player keeps guessing. After each guess, print one of:
    Too low!
    Too high!
    You got it in 4 guesses!        (when the guess is right - then stop)

If they get it on the very first try, print  You got it in 1 guess!
(1 guess, but 2 guesses - real programs care about little things like that!)

EXAMPLE (the secret number is 42):
    Your guess: 50
    Too high!
    Your guess: 25
    Too low!
    Your guess: 42
    You got it in 3 guesses!

PICKING A RANDOM NUMBER:
    secret = random.randint(1, 100)     # any whole number from 1 to 100

(The tests secretly choose the number, so they can check your game.)

HINT:
- Use ask_number() to read each guess - it's ready below (you built it in 0c!)
  So if someone types "abc", it just asks again. That doesn't count as a guess.
- Count the guesses as you go
- A while True loop + break when they get it right
"""

import random


def ask_number(prompt):
    """Keep asking until the person types a whole number. You don't need to change this."""
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("That's not a whole number. Try again.")


def main():
    """Play one game of Guess the Number."""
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
        ("secret 42", 42, ["50", "25", "42"],
         ["Too high!", "Too low!", "You got it in 3 guesses!"]),
        ("secret 7, first try", 7, ["7"],
         ["You got it in 1 guess!"]),
        ("secret 100, with a typo", 100, ["abc", "99", "100"],
         ["That's not a whole number.", "Too low!", "You got it in 2 guesses!"]),
        ("secret 1", 1, ["50", "2", "1"],
         ["Too high!", "Too high!", "You got it in 3 guesses!"]),
    ]

    all_passed = True
    real_randint = random.randint
    for i, (label, secret, answers, expected) in enumerate(tests, 1):
        calls = []

        def fake_randint(a, b):
            calls.append((a, b))
            return secret

        random.randint = fake_randint
        try:
            screen, problem = run_program(main, answers)
        finally:
            random.randint = real_randint
        missing = find_in_order(screen, expected)
        if problem is None and missing is None and calls != [(1, 100)]:
            problem = f"pick the secret with random.randint(1, 100) once (you called it with {calls})"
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
        print("Now YOU play! Click in the box below to type.")
        print()
        main()
