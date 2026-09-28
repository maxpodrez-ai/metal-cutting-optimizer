STOCK_LENGTH = 6000 # длина заготовки, мм
ORDER = {1300: 6, 1900: 6, 3200: 6} #длина детали, мм: количество

def expand_order(order):
    parts = []
    for length, count in order.items():
        for _ in range(count):
            parts.append(length)
    return parts

def first_fit(parts, stock_length):
    remaining = []
    for part in parts:
        found = False
        for j in range(len(remaining)):
            if part <= remaining[j]:
                remaining[j] -= part
                found = True
                break
        if not found:
            remaining.append(stock_length - part)
    return remaining

parts = expand_order(ORDER)
remaining = first_fit(parts, STOCK_LENGTH)
waste = sum(remaining)
waste_pst = round(waste / len(remaining) / STOCK_LENGTH * 100, 2)
print (f'Number of Stocks: {len(remaining)} | Wasted metal: {waste} | Percentage of wasted to stock: {waste_pst}%')