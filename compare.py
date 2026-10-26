from greedy import validate_order, expand_order, print_row, print_header, next_fit, first_fit, lower_bound, remainders
from optimizer import optimal_cut

ORDERS = {
    'Control': {1300: 6, 1900: 6, 3200: 6},
    'A': {1100: 4, 2000: 5, 3200: 6, 2100: 2},
    'B': {2400: 6, 1800: 3, 1000: 2, 3100: 4},
    'C': {1200: 4, 2000: 3, 1300: 3, 3200: 4},
    'Small': {3500: 1, 4000: 1, 2500: 1},
}
STOCK_LENGTH = 6000

def main():
    summary = []
    for name, order in ORDERS.items():
        validate_order(order, STOCK_LENGTH)
        parts = expand_order(order)
        nf_bars = next_fit(parts, STOCK_LENGTH)
        ff_bars = first_fit(parts, STOCK_LENGTH)
        ffd_bars = first_fit(sorted(parts, reverse=True), STOCK_LENGTH)
        optimal_bars = optimal_cut(parts, STOCK_LENGTH)
        lower = lower_bound(parts, STOCK_LENGTH)
        print(f'{name} ({len(parts)} parts)')
        print_header()
        print_row('Next Fit:', nf_bars, STOCK_LENGTH)
        print_row('First Fit:', ff_bars, STOCK_LENGTH)
        print_row('FFD:', ffd_bars, STOCK_LENGTH)
        print_row('Optimal:', optimal_bars, STOCK_LENGTH)
        print("="*38)
        print(f'Lower bound: {lower:>3}')
        print()
        summary.append([name, len(parts), len(nf_bars), len(ff_bars), len(ffd_bars), len(optimal_bars), lower])

    print(f"{'Order':<8} {'Parts':>5} {'NF':>3} {'FF':>3} {'FFD':>3} {'Opt':>3} {'LB':>3}")
    for name, n_parts, nf, ff, ffd, opt, lb in summary:
        print(f'{name:<8} {n_parts:>5} {nf:>3} {ff:>3} {ffd:>3} {opt:>3} {lb:>3}')


if __name__ == '__main__':
    main()