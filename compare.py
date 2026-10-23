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
        nfbars = next_fit(parts, STOCK_LENGTH)
        ffbars = first_fit(parts, STOCK_LENGTH)
        ffdbars = first_fit(sorted(parts, reverse=True), STOCK_LENGTH)
        optimalbars = optimal_cut(parts, STOCK_LENGTH)
        lower = lower_bound(parts, STOCK_LENGTH)
        print(f'{name} ({len(parts)} parts)')
        print_header()
        print_row('Next Fit:', nfbars, STOCK_LENGTH)
        print_row('First Fit:', ffbars, STOCK_LENGTH)
        print_row('FFD:', ffdbars, STOCK_LENGTH)
        print_row('Optimal:', optimalbars, STOCK_LENGTH)
        print("="*38)
        print(f'Lower bound: {lower:>3}')
        print()
        summary.append([name, len(parts), len(nfbars), len(ffbars), len(ffdbars), len(optimalbars), lower])

    print(f"{'Order':<8} {'Parts':>5} {'NF':>3} {'FF':>3} {'FFD':>3} {'Opt':>3} {'LB':>3}")
    for row in summary:
        print(f'{row[0]:<8} {row[1]:>5} {row[2]:>3} {row[3]:>3} {row[4]:>3} {row[5]:>3} {row[6]:>3}')


if __name__ == '__main__':
    main()