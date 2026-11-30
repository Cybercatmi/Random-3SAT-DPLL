
import csv
import random
import time
import platform

from generator import generate_instance
from dpll import solve


# -----------------------------------------
# EXPERIMENT CONFIGURATION
# -----------------------------------------

N = 50

M_VALUES = [
    175, 188, 200, 212, 225, 238, 250
]

REPETITIONS = 50

MASTER_SEED = 20270000

MAX_RECURSIVE_CALLS = 100_000

OUTPUT_FILE = "results_final_clean.csv"


# -----------------------------------------
# EXPERIMENT
# -----------------------------------------

def run_experiment():

    total = len(M_VALUES) * REPETITIONS
    current = 0

    fieldnames = [
        "n",
        "m",
        "alpha",
        "instance_id",
        "seed",
        "status",
        "time_seconds",
        "recursive_calls",
        "decisions",
        "unit_propagations",
        "max_recursive_calls"
    ]

    print("Starting final experiment...")
    print(f"Variables: {N}")
    print(f"Clause counts: {M_VALUES}")
    print(f"Instances per density: {REPETITIONS}")
    print(f"Total instances: {total}")
    print(f"Maximum recursive calls: {MAX_RECURSIVE_CALLS}")
    print()

    # Open the file once and save each result immediately.
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        file.flush()

        for alpha_index, m in enumerate(M_VALUES):

            alpha = m / N

            print(
                f"\nDensity alpha = {alpha:.2f} "
                f"(m = {m})"
            )

            for instance_id in range(REPETITIONS):

                current += 1

                # Each instance receives its own reproducible seed.
                seed = (
                    MASTER_SEED
                    + alpha_index * 1000
                    + instance_id
                )

                rng = random.Random(seed)

                # Generate the formula OUTSIDE the timed section.
                formula = generate_instance(N, m, rng)

                # Measure only the execution of DPLL.
                start = time.perf_counter()

                satisfiable, assignment, stats = solve(
                    formula,
                    max_recursive_calls=MAX_RECURSIVE_CALLS
                )

                elapsed = time.perf_counter() - start

                # Classify the result.
                if satisfiable is True:
                    status = "SAT"
                elif satisfiable is False:
                    status = "UNSAT"
                else:
                    status = "UNKNOWN"

                result = {
                    "n": N,
                    "m": m,
                    "alpha": alpha,
                    "instance_id": instance_id + 1,
                    "seed": seed,
                    "status": status,
                    "time_seconds": elapsed,
                    "recursive_calls": stats["calls"],
                    "decisions": stats["decisions"],
                    "unit_propagations": stats["unit_propagations"],
                    "max_recursive_calls": MAX_RECURSIVE_CALLS
                }

                writer.writerow(result)
                file.flush()

                print(
                    f"  [{current}/{total}] "
                    f"Instance {instance_id + 1}: "
                    f"{status}, "
                    f"time = {elapsed:.6f}s, "
                    f"calls = {stats['calls']}"
                )

    print("\nExperiment completed!")
    print(f"Results saved to {OUTPUT_FILE}")
    print(f"Total instances: {total}")
    print(f"Python version: {platform.python_version()}")


if __name__ == "__main__":
    run_experiment()
