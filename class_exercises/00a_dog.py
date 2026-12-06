"""
=== Exercise 0a: Your First Class - Dog ===

WHAT IS A CLASS?
A class is a BLUEPRINT for making things (called "objects").
Each object has:
    - its own DATA     (called attributes)   e.g. a dog's name and age
    - things it can DO (called methods)      e.g. bark

    rex = Dog("Rex", 3)       # make a dog object from the Dog blueprint
    fido = Dog("Fido", 5)     # make ANOTHER dog - it has its own data

    rex.name                  ->  "Rex"
    fido.name                 ->  "Fido"
    rex.bark()                ->  "Woof! I am Rex"

WHAT IS `self`?
Inside the class, `self` means "THIS particular object".
When you call rex.bark(), Python sets self = rex.
So self.name is "Rex" for rex, and "Fido" for fido.

__init__ is a special method that runs when you CREATE an object.
Use it to save the data:
    self.name = name

TASK:
Finish the Dog class:
1. __init__(name, age)  ->  save name and age as self.name and self.age
2. bark()               ->  return "Woof! I am " + the dog's name
3. human_years()        ->  return the dog's age times 7

EXAMPLES:
rex = Dog("Rex", 3)
rex.name           ->  "Rex"
rex.age            ->  3
rex.bark()         ->  "Woof! I am Rex"
rex.human_years()  ->  21
"""


class Dog:
    def __init__(self, name, age):
        # YOUR CODE HERE
        # save name and age on self
        self.name = name
        self.age = age
        pass

    def bark(self):
        # YOUR CODE HERE
        return f"Woof! I am {self.name}"


    def human_years(self):
        # YOUR CODE HERE
        return self.age * 7



# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing Dog...")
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

    rex = Dog("Rex", 3)
    fido = Dog("Fido", 5)

    check("rex.name", lambda: rex.name, "Rex")
    check("rex.age", lambda: rex.age, 3)
    check("rex.bark()", lambda: rex.bark(), "Woof! I am Rex")
    check("rex.human_years()", lambda: rex.human_years(), 21)
    check("fido.name", lambda: fido.name, "Fido")
    check("fido.bark()", lambda: fido.bark(), "Woof! I am Fido")
    check("fido.human_years()", lambda: fido.human_years(), 35)
    check("Dog('Pup', 0).human_years()", lambda: Dog("Pup", 0).human_years(), 0)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
