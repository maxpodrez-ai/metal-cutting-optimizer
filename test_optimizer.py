from optimizer import optimal_cut
from greedy import expand_order, remainders

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
STOCK_LENGTH = 6000

def collect_parts(bars):
    assembled = []
    for bar in bars:
        assembled.extend(bar)
    return assembled

def test_small_order():
    parts = expand_order({3500: 1, 4000: 1, 2500: 1})
    assert len(optimal_cut(parts, STOCK_LENGTH)) == 2

def test_control_example():
    parts = expand_order(CONTROL_ORDER)
    optimal_result = optimal_cut(parts, STOCK_LENGTH)
    assert len(optimal_result) == 7
    assert sum(remainders(optimal_result, STOCK_LENGTH)) == 3600

def test_optimizer_completeness():
    parts = expand_order(CONTROL_ORDER)
    assembled = collect_parts(optimal_cut(parts, STOCK_LENGTH))
    assert sorted(assembled) == sorted(parts)