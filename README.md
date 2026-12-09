# Metal Cutting Optimizer (1D Cutting Stock)

**Live demo:** https://metal-cutting-optimizer.streamlit.app/

![App screenshot: order input, metrics vs. FFD, cutting plan table and diagram](docs/app.png)

A web app that plans how to cut parts from standard-length bars or pipes with as little waste as possible,
and shows how much metal it saves compared with a simple greedy plan.

## The problem

In manufacturing, parts are cut from standard-length stock (e.g. 6000 mm pipes). A careless cutting plan
leaves many offcuts; in serial production this adds up to real money in wasted material.

## What it does

- Input: stock length, saw kerf and an order (part length × quantity).
- Two plans: First Fit Decreasing (greedy baseline) and an optimal plan with Google OR-Tools (CP-SAT).
- Metrics: bars used, waste %, metal saved compared with the greedy plan.
- The cutting plan as a table (parts, kerf and remainder per bar) and as a diagram.
- CSV export of the cutting map: the position of every part, cut and remainder, ready for the shop floor.

Example — the control order 6 × 1300, 6 × 1900 and 6 × 3200 mm from 6000 mm bars, kerf 3 mm:
FFD needs 8 bars (20.0 % waste), the optimal plan needs 7 (8.6 %). One bar, 6000 mm of metal, saved.

## Results

- Conditions: bar length - 6000 mm, no kerf
- We used the control order of parts 1300 mm, 1900 mm and 3200 mm, 6 items each, three mixed orders (A–C) and a small edge case

| Order | Parts | Next Fit | First Fit | FFD | Optimal | Lower bound |
| --- | --- | --- | --- | --- | --- | --- |
| Control | 18 | 10 | 10 | 8 | 7 | 7 |
| A | 17 | 10 | 9 | 8 | 7 | 7 |
| B | 15 | 8 | 8 | 7 | 6 | 6 |
| C | 14 | 7 | 7 | 6 | 5 | 5 |
| Small | 3 | 3 | 2 | 2 | 2 | 2 |

- Summary: The optimal plan (OR-Tools) reaches the lower bound in every order. A shop should use that plan to minimize waste and the number of bars. Compared with FFD, it saves one bar (6000 mm of metal) in 4 of the 5 orders.
- To reproduce: `.venv\Scripts\python.exe compare.py`


## How it works

- **Model.** Binary variables `x[i][j]` (part *i* is cut from bar *j*) and `y[j]` (bar *j* is used).
  Each part goes to exactly one bar, the parts in a bar fit its length, and the number of bars is minimized.
  The FFD plan sets the number of candidate bars, so the result is never worse than FFD; if the solver runs
  out of time without a solution, the app falls back to FFD.
- **Saw kerf** is handled as an allowance: every part and the bar get +k. This is exact:
  Σ(lᵢ + k) ≤ L + k ⇔ Σlᵢ + (n − 1)·k ≤ L — n parts need n − 1 cuts between them, and the cut after
  the last part only separates the remainder. Both algorithms stay unchanged.
- Details: [docs/cutting_model.md](docs/cutting_model.md), [docs/experiments.md](docs/experiments.md).

## Run locally (Windows)

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Tests:

```bash
.venv\Scripts\python.exe -m pytest
```

## Project structure

| File | What it does |
|---|---|
| `greedy.py` | input validation, greedy algorithms (Next Fit, First Fit, FFD), kerf allowance, waste stats |
| `optimizer.py` | the CP-SAT model |
| `cutting_plan.py` | the cutting map: positioned segments per bar (parts, kerf, remainder) |
| `app.py` | the Streamlit app |
| `test_*.py` | pytest tests, including smoke tests of the app with `AppTest` |
| `compare.py`, `experiment.py` | algorithm comparison and a timing experiment |

## Status

A learning project, built step by step with an AI mentor (Claude Code; the working rules are in
[CLAUDE.md](CLAUDE.md)). Progress log: [SESSION_LOG.md](SESSION_LOG.md); plan: [ROADMAP.md](ROADMAP.md).
The roadmap and the early log entries are in Russian; an English translation is planned.

Tech stack: Python 3.14 · Google OR-Tools · Streamlit · Altair · pytest
