import math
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

def next_fit(parts, stock_length):
    remaining = []
    for part in parts:
        if remaining == []:
            remaining.append(stock_length - part)
        else:
            if part <= remaining[len(remaining) - 1]:
                remaining[len(remaining) - 1] -= part
            else:
                remaining.append(stock_length - part)
    return remaining

parts = expand_order(ORDER)
remaining1 = first_fit(parts, STOCK_LENGTH)
waste1 = sum(remaining1)
waste_pst1 = round(waste1 / len(remaining1) / STOCK_LENGTH * 100, 2)
remaining2 = next_fit(parts, STOCK_LENGTH)
waste2 = sum(remaining2)
waste_pst2 = round(waste2 / len(remaining2) / STOCK_LENGTH * 100, 2)
remaining3 = first_fit(sorted(parts, reverse = True), STOCK_LENGTH)
waste3 = sum(remaining3)
waste_pst3 = round(waste3 / len(remaining3) / STOCK_LENGTH * 100, 2)

print (f'First Fit method: Number of Stocks: {len(remaining1)} | Wasted metal: {waste1} | Percentage of wasted to stock: {waste_pst1}%')
print (f'Next Fit method: Number of Stocks: {len(remaining2)} | Wasted metal: {waste2} | Percentage of wasted to stock: {waste_pst2}%')
print (f'FFD method: Number of Stocks: {len(remaining3)} | Wasted metal: {waste3} | Percentage of wasted to stock: {waste_pst3}%')
