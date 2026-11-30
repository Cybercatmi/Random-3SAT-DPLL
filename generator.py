
import random


def generate_instance(n: int, m: int, rng: random.Random):
    """
    Genera una instancia aleatoria de 3-SAT.

    Parameters:
        n: number of variables.
        m: number of clauses.
        rng: random number generator.

    Returns:
        A list of clauses. Each clause is a tuple of 3 signed integers.

    Convention:
        x1  ->  1
        x2  ->  2
        -x1 -> -1
        -x2 -> -2
    """

    if n < 3:
        raise ValueError("3-SAT requires at least 3 variables.")

    if m < 0:
        raise ValueError("The number of clauses cannot be negative.")

    clauses = []

    for _ in range(m):
        # Select 3 distinct variables uniformly at random.
        variables = rng.sample(range(1, n + 1), 3)

        # Independently choose the sign of each variable.
        clause = tuple(
            variable if rng.random() < 0.5 else -variable
            for variable in variables
        )

        clauses.append(clause)

    return clauses


if __name__ == "__main__":
    # Reproducible example.
    seed = 42
    rng = random.Random(seed)

    n = 5
    m = 3

    formula = generate_instance(n, m, rng)

    print(f"Variables: {n}")
    print(f"Clauses: {m}")
    print(f"Density: {m / n:.2f}")
    print(f"Seed: {seed}")
    print("\nGenerated formula:")

    for clause in formula:
        print(clause)
