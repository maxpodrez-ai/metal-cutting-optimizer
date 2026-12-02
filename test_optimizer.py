from optimizer import optimal_cut
from greedy import expand_order, remainders, collect_parts, first_fit_decreasing, cut_with_kerf

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
STOCK_LENGTH = 6000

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

def test_tiny_time_limit_not_worse_ffd():
    parts = expand_order(CONTROL_ORDER)
    optimal_result = optimal_cut(parts, STOCK_LENGTH, time_limit=0.0001)
    ffd_result = first_fit_decreasing(parts, STOCK_LENGTH)
    assembled = collect_parts(optimal_result)
    assert len(optimal_result) <= len(ffd_result)
    assert sorted(assembled) == sorted(parts)

def test_optimal_cut_kerf_two_halves_need_two_bars():
    assert len(cut_with_kerf(optimal_cut, [3000, 3000], 6000, 3)) == 2