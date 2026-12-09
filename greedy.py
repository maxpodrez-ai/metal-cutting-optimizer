import math

STOCK_LENGTH = 6000 # stock bar length, mm
ORDER = {1300: 6, 1900: 6, 3200: 6} # length of parts, mm: quantity

def validate_order(order, stock_length):
    if stock_length <= 0:
        raise ValueError(f'Stock length {stock_length} mm is equal or smaller than 0')
    if not order:
        raise ValueError("Empty order")
    for length, count in order.items():
        if count <= 0:
            raise ValueError(f"Quantity of parts {length} is equal or less than 0")
        if length > stock_length:
            raise ValueError(f"Part {length} mm is bigger than stock length {stock_length} mm")
        if length <= 0:
            raise ValueError(f"Part {length} mm is equal or smaller than zero")

def expand_order(order):
    parts = []
    for length, count in order.items():
        for _ in range(count):
            parts.append(length)
    return parts

def add_kerf(parts, stock_length, kerf):
    added = []
    stock_length += kerf
    for part in parts:
        added.append(part + kerf)
    return added, stock_length

def remove_kerf(bars, kerf):
    removed = []
    for bar in bars:
        new_bar = []
        for part in bar:
            new_bar.append(part - kerf)
        removed.append(new_bar)
    return removed

def cut_with_kerf(method, parts, stock_length, kerf):
    added, stock_kerf = add_kerf(parts, stock_length, kerf)
    bars_kerf = method(added, stock_kerf)
    return remove_kerf(bars_kerf, kerf)

def collect_parts(bars):
    assembled = []
    for bar in bars:
        assembled.extend(bar)
    return assembled

def lower_bound(parts, stock_length):
    return math.ceil(sum(parts) / stock_length)

def first_fit(parts, stock_length):
    bars = []
    for part in parts:
        found = False
        for i in range(len(bars)):
            if sum(bars[i]) + part <= stock_length:
                bars[i].append(part)
                found = True
                break
        if not found:
            bars.append([part])
    return bars

def first_fit_decreasing(parts, stock_length):
    return first_fit(sorted(parts, reverse=True), stock_length)

def remainders(bars, stock_length):
    remainder = []
    for bar in bars:
        remainder.append(stock_length - sum(bar))
    return remainder

def next_fit(parts, stock_length):
    bars = []
    for part in parts:
        if not bars or stock_length < sum(bars[-1]) + part:
            bars.append([part])
        else:
            bars[-1].append(part)
    return bars

def print_row(title, bars, stock_length):
    remaining = remainders(bars, stock_length)
    waste, waste_pst = waste_stats(bars, stock_length)
    print(f'{title:<10}  {len(remaining):>4}  {waste:>10}  {waste_pst:>8.1f}')

def print_header():
    print(f'{"Method":<10}  {"Bars":>4}  {"Waste, mm":>10}  {"Waste, %":>8}')

def waste_stats(bars, stock_length):
    remaining = remainders(bars, stock_length)
    waste = sum(remaining)
    waste_pst = waste / len(remaining) / stock_length * 100
    return waste, waste_pst

def main():
    validate_order(ORDER, STOCK_LENGTH)
    parts = expand_order(ORDER)
    print_header()
    print_row('Next Fit:',next_fit(parts, STOCK_LENGTH), STOCK_LENGTH)
    print_row('First Fit:',first_fit(parts, STOCK_LENGTH), STOCK_LENGTH)
    print_row('FFD:',first_fit_decreasing(parts, STOCK_LENGTH), STOCK_LENGTH)
    print("="*38)
    print(f'Lower bound: {lower_bound(parts, STOCK_LENGTH):>3}')

if __name__ == '__main__':
    main()
