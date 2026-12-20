# Catan strategy analysis

This repository contains `Math_IA_Final.ipynb`, a Python notebook comparing Catan strategies using an absorbing Markov chain and Monte Carlo simulation.

## Running the notebook

Use Python 3.11 (the version recorded in the notebook metadata).

```sh
python -m venv .venv
```

Activate the virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python -m jupyter notebook Math_IA_Final.ipynb
```

Run the cells in order. Evaluating all 3^8 candidate policies and simulating the highest-ranked valid strategies can take time.

## Method

The notebook constructs reachable states, models resource production with a Poisson distribution, and solves the sparse linear system `(I - Q)t = 1` for expected turns to reach ten victory points. Seeded simulations provide a numerical cross-check.

The model simplifies actual gameplay, including resource types and competition between players. Results describe the model rather than guaranteeing optimal play in a real multiplayer game.
