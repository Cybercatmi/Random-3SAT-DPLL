
# Random 3-SAT: DPLL Solver and Experimental Analysis

Implementation of the DPLL algorithm to solve randomly generated 3-SAT instances, along with an experimental study of how clause density affects computational difficulty.

## Overview

The Boolean Satisfiability Problem (SAT) consists of determining whether there exists a truth assignment that satisfies a given Boolean formula.

In this project, I implemented a DPLL-based SAT solver in Python and conducted experiments on randomly generated 3-SAT instances to investigate the relationship between clause density and problem difficulty.

## Features

- DPLL algorithm implemented in Python.
- Unit propagation.
- Random 3-SAT instance generation.
- Experimental evaluation across different clause densities.
- Analysis of satisfiability, execution time and recursive calls.
- Data visualization using Python.

## Experimental setup

Instances are generated with a fixed number of variables and different clause-to-variable ratios:

\[
\alpha = \frac{m}{n}
\]

where:
- `n` is the number of variables.
- `m` is the number of clauses.
- `alpha` represents clause density.

The experiments explore how changes in clause density affect the solver's behavior.

## Technologies

- Python
- Git
- NumPy / Pandas
- Matplotlib

## How to run

Clone the repository:

```bash
git clone https://github.com/Cybercatmi/random-3sat-dpll.git
cd random-3sat-dpll
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the solver:

```bash
python dpll.py
```

Run the experiments:

```bash
python run_exp.py
```

Generate visualizations:

```bash
python graficos_dpll.py
```

## Project context

Developed as part of an academic research project at Universidad de Chile.

The project explores the experimental behavior of SAT solving algorithms and the relationship between random 3-SAT instance density and computational complexity.


## Results

### Satisfiability by clause density

![Satisfiability](graficos/01_sat_unsat_por_alpha.png)

### Execution time by clause density

![Execution time](graficos/02_tiempos_por_alpha.png)