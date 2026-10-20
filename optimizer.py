STOCK_LENGTH = 6000
ORDER = {1300: 6, 1900: 6, 3200: 6}

def optimal_cut(parts, stock_length, time_limit=10):
    from greedy import first_fit
    from ortools.sat.python import cp_model

    bars = first_fit(parts, stock_length)
    m = len(bars)

    model = cp_model.CpModel()

    flags_bars = []
    flags_parts = []

    for i in range(len(parts)):
        for j in range(len(bars)):
            flags_parts.append(model.new_bool_var(f'x{[i]}{[j]}'))
        model.add(sum(flags_parts('')))