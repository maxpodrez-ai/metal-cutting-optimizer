from greedy import first_fit, expand_order, remainders
from ortools.sat.python import cp_model

STOCK_LENGTH = 6000
ORDER = {1300:6, 1900: 6, 3200: 6}

def optimal_cut(parts, stock_length, time_limit=10, symmetry_breaking=False):
    ffd_bars = first_fit(sorted(parts, reverse = True), stock_length)
    m = len(ffd_bars)
    n = len(parts)
    model = cp_model.CpModel()

    x = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(model.new_bool_var(f"x_{i}_{j}"))
        x.append(row)
    y = []
    for j in range(m):
        y.append(model.new_bool_var(f"y_{j}"))

    for i in range(n):
        model.add(sum(x[i]) == 1)

    for j in range(m):
        used_length = 0
        for i in range(n):
            used_length += x[i][j] * parts[i]
        model.add(used_length <= stock_length * y[j])

    if symmetry_breaking:
        for j in range(m-1):
            model.add(y[j] >= y[j+1])

    model.minimize(sum(y))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    status = solver.solve(model)

    optimal_solution = []
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        for j in range(m):
            optimal_solution.append([])
            for i in range(n):
                if solver.value(x[i][j]) == 1:
                    optimal_solution[j].append(parts[i])
        non_empty_solution = []
        for bar in optimal_solution:
            if bar != []:
                non_empty_solution.append(bar)
        if len(non_empty_solution) <= len(ffd_bars):
            return non_empty_solution
        else:
            return ffd_bars
    else:
        return ffd_bars

if __name__ == "__main__":
    optimal_result = optimal_cut(expand_order(ORDER), STOCK_LENGTH)
    print(f'Bars: {len(optimal_result)}')
    for bar in optimal_result:
        print(bar)
    print(f'Waste: {sum(remainders(optimal_result, STOCK_LENGTH))}')
