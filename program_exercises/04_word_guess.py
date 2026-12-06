"""
=== Exercise 04: Guess the Word (Challenge!) ===

TASK:
The computer picks a secret word. The player guesses ONE LETTER at a time
and has 6 lives. Each turn:

    1. Show the word with the letters found so far:   Word: p _ z z _
       (each letter or _ is separated by ONE space)
    2. Ask:  Guess a letter:
    3. Check the guess (make it lowercase first, so "P" counts as "p"):
         not exactly one letter     ->  Please type one letter.
         guessed it before          ->  You already guessed that.
         it's in the word           ->  Yes!
         it's NOT in the word       ->  No! Lives left: 5       (lose a life)
       "Please type one letter." and "You already guessed that." don't cost a life.
    4. Every letter found?   ->  You win! The word was pizza.     (stop)
       No lives left?        ->  You lose! The word was pizza.    (stop)

EXAMPLE (the word is pizza):
    Word: _ _ _ _ _
    Guess a letter: p
    Yes!
    Word: p _ _ _ _
    Guess a letter: z
    Yes!
    Word: p _ z z _
    Guess a letter: x
    No! Lives left: 5
    Word: p _ z z _
    Guess a letter: i
    Yes!
    Word: p i z z _
    Guess a letter: a
    Yes!
    You win! The word was pizza.

PICKING A RANDOM WORD:
    word = random.choice(WORDS)       # picks one item from the list

HINT:
- Keep the guessed letters in a SET:  guessed = set()
- Build the display one letter at a time: the letter if it's in guessed,
  otherwise "_". Then  " ".join(pieces)  puts spaces between them.
- "One letter" means:  len(guess) == 1 and guess.isalpha()
- How do you know every letter was found? Check if each letter of the word
  is in guessed... or check if the display still has a "_" in it!

This one is long. Write a bit, run it, write a bit more!
"""

import random

WORDS = ["python", "turtle", "rocket", "pizza", "banana", "garden", "planet", "monkey"]


def main():
    """Play one game of Guess the Word."""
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
        ("win with pizza", "pizza", ["p", "z", "x", "i", "a"],
         ["Word: _ _ _ _ _", "Yes!", "Word: p _ _ _ _", "Yes!", "Word: p _ z z _",
          "No! Lives left: 5", "Word: p _ z z _", "Yes!", "Word: p i z z _", "Yes!",
          "You win! The word was pizza."]),
        ("lose with rocket", "rocket", ["a", "b", "d", "f", "g", "h"],
         ["No! Lives left: 5", "No! Lives left: 4", "No! Lives left: 3",
          "No! Lives left: 2", "No! Lives left: 1", "No! Lives left: 0",
          "You lose! The word was rocket."]),
        ("silly typing", "pizza", ["ab", "7", "", "P", "p", "i", "z", "a"],
         ["Please type one letter.", "Please type one letter.", "Please type one letter.",
          "Yes!", "You already guessed that.", "Yes!", "Yes!", "Yes!",
          "You win! The word was pizza."]),
        ("same wrong letter twice", "monkey", ["x", "x", "m", "o", "n", "k", "e", "y"],
         ["No! Lives left: 5", "You already guessed that.", "Word: _ _ _ _ _ _",
          "Yes!", "Word: m _ _ _ _ _", "You win! The word was monkey."]),
        ("lose on the last life", "banana", ["b", "q", "w", "e", "r", "t", "y"],
         ["Yes!", "Word: b _ _ _ _ _", "No! Lives left: 0", "You lose! The word was banana."]),
    ]

    all_passed = True
    real_choice = random.choice
    for i, (label, word, answers, expected) in enumerate(tests, 1):
        calls = []

        def fake_choice(items):
            calls.append(items)
            return word

        random.choice = fake_choice
        try:
            screen, problem = run_program(main, answers)
        finally:
            random.choice = real_choice
        missing = find_in_order(screen, expected)
        if problem is None and missing is None:
            if calls != [WORDS]:
                problem = "pick the word with random.choice(WORDS) once"
            elif label in ("silly typing", "same wrong letter twice") and "Lives left: 4" in screen:
                problem = "a repeated or silly guess should NOT cost a life"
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
