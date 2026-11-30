
import random
from itertools import product

from generator import generate_instance
from dpll import solve


def brute_force(clauses, n):
    """Checks satisfiability by testing every possible assignment."""

    for values in product([False, True], repeat=n):
        assignment = {
            i + 1: values[i]
            for i in range(n)
        }

        satisfies_formula = all(
            any(
                assignment[abs(literal)] == (literal > 0)
                for literal in clause
            )
            for clause in clauses
        )

        if satisfies_formula:
            return True

    return False


def main():
    rng = random.Random(12345)

    tests = 200

    for test in range(tests):
        n = rng.randint(3, 8)
        m = rng.randint(1, 25)

        formula = generate_instance(n, m, rng)

        dpll_result, _, _ = solve(formula)
        brute_result = brute_force(formula, n)

        if dpll_result != brute_result:
            print("ERROR: Results do not match!")
            print("Formula:", formula)
            print("DPLL:", dpll_result)
            print("Brute force:", brute_result)
            return

    print(f"All {tests} tests passed!")


if __name__ == "__main__":
    main()

