"""
=== Project 01: Grade Book ===

Time to put it all together: a CLASS that stores a DICTIONARY of DICTIONARIES,
and uses find_max, averages and sorting.

TASK:
Build a GradeBook class for a teacher.

1. __init__()
       Start with an empty dictionary:  self.scores = {}
       It will look like this once scores are added:
           {
               "Amy": {"math": 90, "art": 80},
               "Ben": {"math": 70, "art": 95},
           }

2. add_score(name, subject, score)
       Save the score. If the student is new, make an empty dict for them first.
       If the student already has a score for that subject, REPLACE it.

3. get_average(name)
       Return the student's average over all their subjects, rounded to 1 decimal.
       If the student isn't in the grade book, return None.

4. best_in(subject)
       Return the NAME of the student with the highest score in that subject.
       Ties: the student who was added FIRST wins.
       Nobody has that subject?  Return None.
       (Careful: not every student has every subject!)

5. ranking()
       Return a list of all names, from HIGHEST average to LOWEST.
       Ties: keep the order students were first added.

EXAMPLE:
gb = GradeBook()
gb.add_score("Amy", "math", 90)
gb.add_score("Amy", "art", 80)
gb.add_score("Ben", "math", 70)
gb.add_score("Ben", "art", 95)
gb.get_average("Amy")     ->  85.0
gb.best_in("art")         ->  "Ben"
gb.ranking()              ->  ["Amy", "Ben"]     (85.0 beats 82.5)

HINTS:
- self.scores[name][subject] = score
- For ranking(), sorted() with a key function that calls self.get_average
  works great:  sorted(self.scores, key=..., reverse=True)
  (looping over a dictionary gives you its keys - the names!)
"""


class GradeBook:
    def __init__(self):
        # YOUR CODE HERE
        pass

    def add_score(self, name, subject, score):
        # YOUR CODE HERE
        pass

    def get_average(self, name):
        # YOUR CODE HERE
        pass

    def best_in(self, subject):
        # YOUR CODE HERE
        pass

    def ranking(self):
        # YOUR CODE HERE
        pass


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing GradeBook...")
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

    gb = GradeBook()
    check("empty grade book: ranking()", lambda: gb.ranking(), [])
    check("empty grade book: best_in('math')", lambda: gb.best_in("math"), None)

    try:
        gb.add_score("Amy", "math", 90)
        gb.add_score("Amy", "art", 80)
        gb.add_score("Ben", "math", 70)
        gb.add_score("Ben", "art", 95)
        gb.add_score("Cal", "math", 90)
        gb.add_score("Cal", "art", 60)
        gb.add_score("Dee", "music", 88)
    except Exception as e:
        print(f"ERROR while adding scores: {type(e).__name__}: {e}")

    check("scores stored for Amy", lambda: gb.scores.get("Amy"), {"math": 90, "art": 80})
    check("get_average('Amy')", lambda: gb.get_average("Amy"), 85.0)
    check("get_average('Ben')", lambda: gb.get_average("Ben"), 82.5)
    check("get_average('Cal')", lambda: gb.get_average("Cal"), 75.0)
    check("get_average('Dee')", lambda: gb.get_average("Dee"), 88.0)
    check("get_average('Zed') - not here", lambda: gb.get_average("Zed"), None)
    check("best_in('math') - Amy and Cal tie", lambda: gb.best_in("math"), "Amy")
    check("best_in('art')", lambda: gb.best_in("art"), "Ben")
    check("best_in('music') - only Dee", lambda: gb.best_in("music"), "Dee")
    check("best_in('science') - nobody", lambda: gb.best_in("science"), None)
    check("ranking()", lambda: gb.ranking(), ["Dee", "Amy", "Ben", "Cal"])

    try:
        gb.add_score("Cal", "art", 100)   # Cal retakes the art test!
    except Exception as e:
        print(f"ERROR while replacing a score: {type(e).__name__}: {e}")

    check("Cal's new average", lambda: gb.get_average("Cal"), 95.0)
    check("best_in('art') after retake", lambda: gb.best_in("art"), "Cal")
    check("ranking() after retake", lambda: gb.ranking(), ["Cal", "Dee", "Amy", "Ben"])

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
