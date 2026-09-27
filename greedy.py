STOCK_LENGTH = 6000 # длина заготовки, мм
PARTS = {1300: 6, 1900: 6, 3200: 6} #длина детали, мм: количество
bars = []
waste = 0
total = 0
used = []

for length, count in PARTS.items():
    for i in range(count):
        bars.append(length)
        total += length
print(bars)

for i in range(len(bars)):
    k = 0
    for j in range(len(used)):
        if bars[i] <= used[j]:
            used[j] -= bars[i]
            k = 1
            break
    if k == 0:
        used.append(STOCK_LENGTH - bars[i])

for i in range(len(used)):
    waste += used[i]

print ('Number of Stocks: ', len(used), 'Wasted metal: ', waste, 'Percentage of wasted to used: ', round((waste / len(used) / STOCK_LENGTH * 100),2),'%')