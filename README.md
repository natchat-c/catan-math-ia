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

## State and policy representation

Each transient state is a tuple `(S, C, L, D_vp, D_k, D_p, H)`, representing settlements, cities, road length, victory-point cards, knight cards, progress cards, and pooled resources. The initial state has two settlements and a road length of two, with zero cards and resources. The absorbing state `W` represents reaching at least ten victory points.

A policy selects one action for each victory-point total from 2 through 9: settlement plus road (`S`), city upgrade (`C`), or development card (`DC`). An unaffordable action waits for resources rather than switching to an alternative. The resource stock is capped at 20, and development cards are drawn without replacement. Policies that encounter an impossible action in a reachable state are excluded from the ranking.

The Monte Carlo check samples the same transition probabilities as the analytical model; it checks numerical agreement, not whether the assumptions accurately represent multiplayer Catan.
