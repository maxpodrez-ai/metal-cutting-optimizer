# Metal Cutting Optimizer (1D Cutting Stock)

> 🚧 Work in progress

A web app that finds a cutting plan for standard-length bars and pipes with minimal waste,
and shows how much material it saves compared to a naive greedy approach.

## The problem

In manufacturing, parts are cut from standard-length stock (e.g. 6000 mm pipes).
A careless cutting plan leaves many short, unusable offcuts. On serial production
this adds up to real money in wasted material.

## Features (planned)

- Input: stock length and a list of parts (length × quantity)
- Optimal cutting plan using Google OR-Tools
- Comparison with a greedy (first-fit) heuristic: bars used, waste %
- Visual cutting diagram
- Saw kerf (blade width) support

## Tech stack

Python · Google OR-Tools · Streamlit

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
