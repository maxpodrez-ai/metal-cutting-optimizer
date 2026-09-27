STOCK_LENGTH = 6000 # длина заготовки, мм
ORDER = {1300: 6, 1900: 6, 3200: 6} #длина детали, мм: количество
parts = []
remaining = []

for length, count in ORDER.items():
    for _ in range(count):
        parts.append(length)
print(parts)

for part in parts:
    found = False
    for _ in range(len(remaining)):
        if part <= remaining[_]:
            remaining[_] -= part
            found = True
            break
    if not found:
        remaining.append(STOCK_LENGTH - part)

waste = sum(remaining)
waste_pst = round(waste / len(remaining) / STOCK_LENGTH * 100, 2)
print (f'Number of Stocks: {len(remaining)} | Wasted metal: {waste} | Percentage of wasted to stock: {waste_pst}%')