import time
from optimizer import optimal_cut
from greedy import validate_order, lower_bound, expand_order

STOCK_LENGTH = 6000
ORDERS = {
    'Control': {1300: 6, 1900: 6, 3200: 6},
    'Big34': {1400: 6, 2500: 8, 2400: 7, 1100: 3, 1800: 7, 2600: 3},
    'Big51': {3300: 10, 2200: 9, 1500: 5, 2400: 6, 1400: 5, 1300: 9, 3200: 3, 3000: 4},
    'Big72': {1200: 9, 3100: 12, 2500: 10, 800: 5, 1600: 8, 700: 4, 1500: 3,
            2200: 5, 1900: 10, 2000: 6},
    }

def measure(parts, stock_length, symmetry):
    times = []
    for _ in range(3):
        start = time.perf_counter()
        optimal_cut(parts, stock_length, time_limit=30, symmetry_breaking=symmetry)
        times.append(time.perf_counter() - start)
    return times

def main():
    summary = []
    for name, order in ORDERS.items():
        validate_order(order, STOCK_LENGTH)
        parts = expand_order(order)
        optimal_bars = optimal_cut(parts, STOCK_LENGTH, time_limit=30)
        non_sym = sorted(measure(parts, STOCK_LENGTH, False))
        sym = sorted(measure(parts, STOCK_LENGTH, True))
        lower = lower_bound(parts, STOCK_LENGTH)
        summary.append([name, len(parts), lower, len(optimal_bars), non_sym[0], non_sym[1], non_sym[2], sym[0], sym[1], sym[2]])

    print(f"{'Order':<8} {'Parts':>5} {'LB':>3} {'Bars':>4} {'Non-Sym min':>11} {'Non-Sym med':>11} {'Non-Sym max':>11} {
    'Sym min':>11} {'Sym med':>11} {'Sym max':>11} ")
    for name, n_parts, lb, opt, non_min, non_med, non_max, sym_min, sym_med, sym_max in summary:
        print(f"{name:<8} {n_parts:>5} {lb:>3} {opt:>4} {non_min:>11.4f} {non_med:>11.4f} {non_max:>11.4f} {
        sym_min:>11.4f} {sym_med:>11.4f} {sym_max:>11.4f}")

if __name__ == '__main__':
    main()