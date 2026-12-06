"""
=== Exercise 02: Quiz Time ===

TASK:
Make a quiz! main(questions) gets a list of (question, answer) tuples.
For each one:
    - ask the question (put a space after it, so the typing doesn't stick to it)
    - if the answer is right, print  Correct!
    - if not, print  Wrong! The answer was 56.     (with the real answer)
At the end print  You scored 2 out of 3.
And if they got EVERY question right, also print  Perfect score!

Be kind to the player:
    "Paris", "paris", "PARIS" and "  paris " all count as right.

EXAMPLE:
    What is 7 x 8? 56
    Correct!
    What is the capital of France? paris
    Correct!
    How many legs does a spider have? 6
    Wrong! The answer was 8.
    You scored 2 out of 3.

HINT:
- Loop over the questions:   for question, answer in questions:
- .strip() removes spaces at the ends, .lower() makes everything small:
      "  PaRis ".strip().lower()  ->  "paris"
  Do the same to BOTH sides before comparing.

Then change QUESTIONS to your own questions and quiz your family!
"""

QUESTIONS = [
    ("What is 7 x 8?", "56"),
    ("What is the capital of France?", "Paris"),
    ("How many legs does a spider have?", "8"),
    ("What planet is known as the Red Planet?", "Mars"),
    ("What do bees make?", "honey"),
]


def main(questions=QUESTIONS):
    """Ask every question and keep score."""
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

    qs = [
        ("What is 7 x 8?", "56"),
        ("What color do you get from blue and yellow?", "green"),
        ("How many legs does a spider have?", "8"),
    ]
    tests = [
        ("two right, one wrong", qs, ["56", "Green", "6"],
         ["What is 7 x 8?", "Correct!",
          "What color do you get from blue and yellow?", "Correct!",
          "How many legs does a spider have?", "Wrong! The answer was 8.",
          "You scored 2 out of 3."], False),
        ("all right, messy typing", qs, ["  56 ", "GREEN", "8"],
         ["Correct!", "Correct!", "Correct!", "You scored 3 out of 3.", "Perfect score!"], True),
        ("all wrong", qs, ["", "red", "eight"],
         ["Wrong! The answer was 56.", "Wrong! The answer was green.",
          "Wrong! The answer was 8.", "You scored 0 out of 3."], False),
        ("answer with capitals", [("Capital of Italy?", "Rome")], ["rome"],
         ["Correct!", "You scored 1 out of 1.", "Perfect score!"], True),
        ("one question, wrong", [("Capital of Italy?", "Rome")], ["Paris"],
         ["Wrong! The answer was Rome.", "You scored 0 out of 1."], False),
    ]

    all_passed = True
    for i, (label, questions, answers, expected, perfect) in enumerate(tests, 1):
        screen, problem = run_program(lambda: main(questions), answers)
        missing = find_in_order(screen, expected)
        if problem is None and missing is None and not perfect and "Perfect score!" in screen:
            problem = "it said Perfect score! but not every answer was right"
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
        print("Now YOU take the quiz! Click in the box below to type.")
        print()
        main()
