# Experiment what makes an order slow to optimize

## Hypotheses
- H1 - The more parts we have, the longer the solver takes
- H2 - The symmetry-breaking constraint y[j] >= y[j+1] makes the solver faster
- H3 - If the optimum is greater than the lower bound, the solver has to search all through many combinations to prove optimality

## Results of the experiment

optimal_cut was run wuth a 30 seconds time limit. All solves finished well before the limit, so optimality was proven every time. The experiment was repeated 3 times; in each run, every order was solved 3 times per variant(9 measurements per variant in total).

Run 1:
```
Order      LB  Bars   No Symmetry: min … max (med) (s)    With symmetry: min … max (med) (s)
Control     7     7   0.03 … 0.09 (0.03)                  0.03 … 0.03 (0.03)
Big34      12    13   5.4 … 9.7 (5.5)                     7.0 … 7.8 (7.6)
Big51      20    20   0.13 … 0.19 (0.16)                  0.17 … 0.19 (0.19)
Big72      24    24   0.26 … 0.30 (0.26)                  0.22 … 0.22 (0.22)
```
Run 2:
```
Order      LB  Bars   No Symmetry: min … max (med) (s)    With symmetry: min … max (med) (s)
Control     7     7   0.03 … 0.03 (0.03)                  0.03 … 0.03 (0.03)
Big34      12    13   5.2 … 14.1 (7.7)                    7.2 … 14.5 (7.3)
Big51      20    20   0.13 … 0.18 (0.13)                  0.14 … 0.19 (0.17)
Big72      24    24   0.25 … 0.27 (0.26)                  0.21 … 0.22 (0.22)
```
Run 3:
```
Order      LB  Bars   No Symmetry: min … max (med) (s)   With symmetry: min … max (med) (s)
Control     7     7   0.03 … 0.09 (0.03)                 0.03 … 0.03 (0.03)
Big34      12    13   7.9 … 10.5 (9.0)                   6.9 … 11.9 (11.9)
Big51      20    20   0.13 … 0.18 (0.16)                 0.14 … 0.19 (0.18)
Big72      24    24   0.25 … 0.30 (0.27)                 0.20 … 0.22 (0.21)
```
Big 34 (all runs):
```
Order      LB  Bars   No Symmetry: min … max (med) (s)    With symmetry: min … max (med) (s)
Big34 x9   12    13   5.2 … 14.1 (7.9)                    6.9 … 14.5 (7.6)
```
## Conclusions

- H1 - partially confirmed (0.03 -> 0.26 for parts quantity 18 -> 72), but when the optimum exceeds the lower bound, it creates time spike (Big34 with parts quantity 34 is 30-50 times slower than Big 51 and Big 72 with 51 and 72 parts respectively). So the quantity of parts is not the main factor;
- H2 - is inconclusive, results with and without symmetry didn't give us specific 'winner'. Median 7.9 vs 7.6 and ranges 5.2-14.1 vs 6.9-14.5 are almost identical;
- H3 - confirmed on Big34 order - the only order, where optimal solution gives more bars, than lower bound, and the only slow one.

## What's next

I suggest that the time limit for bigger orders, which have optimal bigger than lower bound, might be calculated feasible instead, because they would limit with time_limit. Perhaps, the time limit could also scale with order size.