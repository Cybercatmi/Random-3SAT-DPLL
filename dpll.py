
def simplify(clauses, literal):
    """
    Simplifies a formula after assigning a literal to True.
    """
    simplified = []

    for clause in clauses:
        if literal in clause:
            continue

        new_clause = tuple(
            x for x in clause if x != -literal
        )

        simplified.append(new_clause)

    return simplified


def unit_propagation(clauses, assignment, stats):
    """
    Repeatedly applies unit propagation.

    Returns:
        simplified clauses,
        updated assignment,
        whether a contradiction was found.
    """
    clauses = list(clauses)
    assignment = assignment.copy()

    while True:
        # An empty clause means a contradiction.
        if any(len(clause) == 0 for clause in clauses):
            return clauses, assignment, True

        # Find a unit clause.
        unit = next(
            (clause[0] for clause in clauses if len(clause) == 1),
            None
        )

        if unit is None:
            break

        variable = abs(unit)
        value = unit > 0

        # Check whether this variable was already assigned.
        if variable in assignment:
            if assignment[variable] != value:
                return clauses, assignment, True
        else:
            assignment[variable] = value
            stats["unit_propagations"] += 1

        clauses = simplify(clauses, unit)

    return clauses, assignment, False


def choose_variable(clauses):
    """
    Selects the unassigned variable with the highest
    number of occurrences in the remaining clauses.

    Ties are broken by choosing the smallest variable index.
    """
    frequencies = {}

    for clause in clauses:
        for literal in clause:
            variable = abs(literal)
            frequencies[variable] = (
                frequencies.get(variable, 0) + 1
            )

    if not frequencies:
        return None

    return min(
        frequencies,
        key=lambda variable: (-frequencies[variable], variable)
    )


def dpll_recursive(clauses, assignment, stats, max_recursive_calls):
    """
    Recursive DPLL algorithm.

    Returns:
        True  -> SAT
        False -> UNSAT
        None  -> execution limit reached
    """

    # Check the computational limit before starting another call.
    if stats["calls"] >= max_recursive_calls:
        stats["timed_out"] = True
        return None, None

    stats["calls"] += 1

    # Apply unit propagation.
    clauses, assignment, conflict = unit_propagation(
        clauses, assignment, stats
    )

    if conflict:
        return False, None

    # If no clauses remain, the formula is satisfied.
    if not clauses:
        return True, assignment

    # Choose a variable for branching.
    variable = choose_variable(clauses)

    if variable is None:
        return True, assignment

    stats["decisions"] += 1

    # Try the variable as True, then as False.
    for literal in (variable, -variable):
        new_assignment = assignment.copy()
        new_assignment[variable] = literal > 0

        new_clauses = simplify(clauses, literal)

        satisfiable, result = dpll_recursive(
            new_clauses,
            new_assignment,
            stats,
            max_recursive_calls
        )

        # Propagate the execution limit upwards.
        if satisfiable is None:
            return None, None

        if satisfiable:
            return True, result

    return False, None


def solve(clauses, max_recursive_calls=100_000):
    """
    Solves a 3-SAT instance using DPLL.

    Returns:
        satisfiable: True, False, or None (limit reached)
        assignment: satisfying assignment or None
        stats: algorithm statistics
    """

    stats = {
        "calls": 0,
        "decisions": 0,
        "unit_propagations": 0,
        "timed_out": False
    }

    satisfiable, assignment = dpll_recursive(
        clauses,
        {},
        stats,
        max_recursive_calls
    )

    return satisfiable, assignment, stats


if __name__ == "__main__":
    # Example 1: satisfiable formula
    formula_sat = [
        (1, 2, 3),
        (-1, 2, 3),
        (1, -2, 3)
    ]

    # Example 2: unsatisfiable formula
    formula_unsat = [
        (1,),
        (-1,)
    ]

    for name, formula in [
        ("SAT example", formula_sat),
        ("UNSAT example", formula_unsat)
    ]:
        result, assignment, stats = solve(formula)

        print(f"\n{name}")

        if result is True:
            print("Status: SAT")
        elif result is False:
            print("Status: UNSAT")
        else:
            print("Status: UNKNOWN")

        print("Assignment:", assignment)
        print("Recursive calls:", stats["calls"])
        print("Decisions:", stats["decisions"])
        print("Unit propagations:", stats["unit_propagations"])
