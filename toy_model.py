from ortools.sat.python import cp_model

MILLING_HOURS = 100
LATHE_HOURS = 90
MAX_FLANGES = 25
GREEDY_PROFIT = 1850

upper_a = min(MILLING_HOURS // 2, int(LATHE_HOURS))

upper_b = min(LATHE_HOURS // 3, int(MILLING_HOURS))

model = cp_model.CpModel()

a = model.new_int_var(0, upper_a, "Brackets per week")  # Machine limitation
b = model.new_int_var(0, upper_b, "Flanges per week")  # Machine limitation

model.add(b <= MAX_FLANGES)
model.add(2 * a + b <= MILLING_HOURS)
model.add(a + 3 * b <= LATHE_HOURS)

model.maximize(40 * a + 50 * b)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status == cp_model.OPTIMAL:
    milling = 2 * solver.value(a) + solver.value(b)
    lathe = solver.value(a) + 3 * solver.value(b)
    print(f'Brackets: {solver.value(a)}, Flanges: {solver.value(b)}, total profit: {solver.objective_value:.0f} EUR')
    print(f'Milling Machine, hours used: {milling} / {MILLING_HOURS} hours. Lathe Machine, hours used: {lathe} / {LATHE_HOURS} hours')
    print(
        f'Optimal solution: {solver.objective_value:.0f} EUR vs Greedy solution: {GREEDY_PROFIT} EUR. Gain: {solver.objective_value - GREEDY_PROFIT:.0f} EUR')
else:
    print('No optimal solution:', solver.status_name(status))

