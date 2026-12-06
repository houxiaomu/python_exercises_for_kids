"""
=== Exercise 01: Bank Account ===

TASK:
Write a BankAccount class that keeps money safe and follows the rules.

1. __init__(owner, balance=0)
       save the owner's name and the starting balance
       (balance=0 means: if no balance is given, start with 0)

2. deposit(amount)
       amount must be MORE than 0
       - OK:      add it to the balance and return True
       - Not OK:  change nothing and return False

3. withdraw(amount)
       amount must be MORE than 0, and NOT more than the balance
       - OK:      take it from the balance and return True
       - Not OK:  change nothing and return False

4. get_balance()
       return the current balance

EXAMPLES:
acc = BankAccount("Mia", 100)
acc.get_balance()     ->  100
acc.deposit(50)       ->  True      (balance is now 150)
acc.withdraw(30)      ->  True      (balance is now 120)
acc.withdraw(500)     ->  False     (not enough money! still 120)
acc.deposit(-10)      ->  False     (that's not a real deposit! still 120)
acc.get_balance()     ->  120

empty = BankAccount("Leo")
empty.get_balance()   ->  0

WHY USE A CLASS?
The rules live INSIDE the class. Nobody can withdraw too much,
because withdraw() always checks first. That keeps the money safe!
"""


class BankAccount:
    def __init__(self, owner, balance=0):
        # YOUR CODE HERE
        self.owner = owner
        self.balance = balance
        pass

    def deposit(self, amount):
        # YOUR CODE HERE
        if amount > 0:
            self.balance += amount
            return True
        else:
            return False

    def withdraw(self, amount):
        # YOUR CODE HERE
        if self.balance - amount >= 0 and amount > 0:
            self.balance = self.balance - amount
            return True
        else:
            return False

    def get_balance(self):
        # YOUR CODE HERE
        return self.balance


# ============ TEST CODE (DO NOT MODIFY) ============
def run_tests():
    print("Testing BankAccount...")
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

    acc = BankAccount("Mia", 100)
    check("owner", lambda: acc.owner, "Mia")
    check("starting balance", lambda: acc.get_balance(), 100)
    check("deposit(50)", lambda: acc.deposit(50), True)
    check("balance after deposit", lambda: acc.get_balance(), 150)
    check("withdraw(30)", lambda: acc.withdraw(30), True)
    check("balance after withdraw", lambda: acc.get_balance(), 120)
    check("withdraw(500) - too much", lambda: acc.withdraw(500), False)
    check("deposit(-10) - not allowed", lambda: acc.deposit(-10), False)
    check("deposit(0) - not allowed", lambda: acc.deposit(0), False)
    check("withdraw(-5) - not allowed", lambda: acc.withdraw(-5), False)
    check("balance unchanged", lambda: acc.get_balance(), 120)
    check("withdraw(120) - everything", lambda: acc.withdraw(120), True)
    check("balance is 0", lambda: acc.get_balance(), 0)

    empty = BankAccount("Leo")
    check("no starting balance", lambda: empty.get_balance(), 0)
    check("withdraw from empty", lambda: empty.withdraw(1), False)

    print("-" * 40)
    if all_passed:
        print("ALL TESTS PASSED! Great job!")
    else:
        print("Some tests failed. Keep trying!")
    return all_passed


if __name__ == "__main__":
    run_tests()
