"""
=== Exercise 03: To-Do List App ===

TASK:
Build a to-do list app that keeps asking for a COMMAND (with the prompt "> ")
until the person types quit. These are the commands:

    COMMAND            WHAT IT DOES                 IT PRINTS
    add <something>    adds it to the end           Added: <something>
    list               shows every item, numbered   1. feed the cat
                                                    2. do homework
                       ...or if the list is empty   Nothing to do!
    done <number>      removes that item            Finished: <the item>
                       ...if there's no such item   No item <number>.
    quit               stops the app                Bye!
    anything else                                   Unknown command.

EXAMPLE:
    > add feed the cat
    Added: feed the cat
    > add do homework
    Added: do homework
    > list
    1. feed the cat
    2. do homework
    > done 1
    Finished: feed the cat
    > list
    1. do homework
    > done 7
    No item 7.
    > quit
    Bye!

HINT:
- Keep the items in a list:  todos = []
- Inside a while True loop, read the command and check which one it is:
      command.startswith("add ")   ->  the item is  command[4:]
      command.startswith("done ")  ->  the number is  command[5:]
- People count from 1, but list positions start at 0!  "done 1" is todos[0]
- "done abc" or "done 0" or "done 99" -> No item abc. / No item 0. / No item 99.
  (try/except from 0c helps with "abc")
- todos.pop(i) removes item i AND gives it back to you

This is how lots of real apps work: a loop that reads a command,
does it, and goes back for the next one.
"""


def main():
    """Run the to-do list app until the person types quit."""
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
        ("add and list", ["add feed the cat", "add do homework", "list", "quit"],
         ["Added: feed the cat", "Added: do homework",
          "1. feed the cat", "2. do homework", "Bye!"]),
        ("empty list", ["list", "quit"],
         ["Nothing to do!", "Bye!"]),
        ("done in the middle", ["add a", "add b", "add c", "done 2", "list", "quit"],
         ["Finished: b", "1. a", "2. c", "Bye!"]),
        ("finish everything", ["add read a book", "done 1", "list", "quit"],
         ["Finished: read a book", "Nothing to do!", "Bye!"]),
        ("bad numbers", ["done 1", "add x", "done 5", "done 0", "done abc", "list", "quit"],
         ["No item 1.", "Added: x", "No item 5.", "No item 0.", "No item abc.", "1. x", "Bye!"]),
        ("unknown command", ["jump", "quit"],
         ["Unknown command.", "Bye!"]),
    ]

    all_passed = True
    for i, (label, answers, expected) in enumerate(tests, 1):
        screen, problem = run_program(main, answers)
        missing = find_in_order(screen, expected)
        if problem is None and missing is None and label == "done in the middle" and "2. b" in screen:
            problem = "item b should be gone after done 2"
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
        print("Now YOU try it! Commands: add ..., list, done <number>, quit")
        print()
        main()
