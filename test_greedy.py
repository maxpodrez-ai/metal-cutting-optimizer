from greedy import expand_order, first_fit, next_fit, lower_bound, validate_order, remainders, collect_parts, add_kerf, remove_kerf
import pytest
CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}

def test_expand_order():
    assert expand_order({1300: 2, 800: 3}) == [1300, 1300, 800, 800, 800]

def test_first_fit_control_example():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(parts, 6000)
    remaining = remainders(bars, 6000)
    assert len(remaining) == 10
    assert sum(remaining) == 21600

def test_next_fit_exact_fit():
    parts = expand_order({3000: 2})
    bars = next_fit(parts, 6000)
    remaining = remainders(bars, 6000)
    assert remaining == [0]

def test_first_fit_exact_fit():
    parts = expand_order({3000: 2})
    bars = first_fit(parts, 6000)
    remaining = remainders(bars, 6000)
    assert remaining == [0]

def test_ffd_control_example():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(sorted(parts, reverse=True), 6000)
    remaining = remainders(bars, 6000)
    assert len(remaining) == 8
    assert sum(remaining) == 9600

def test_lower_bound_control_example():
    parts = expand_order(CONTROL_ORDER)
    a = lower_bound(parts, 6000)
    assert a == 7

def test_next_fit_differs_from_first_fit():
    parts = expand_order({3500: 1, 4000: 1, 2500: 1})
    bars = next_fit(parts, 6000)
    assert len(bars) == 3
    bars = first_fit(parts, 6000)
    assert len(bars) == 2

def test_balance_first_fit():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(parts, 6000)
    remaining = remainders(bars, 6000)
    parts_total = sum(parts)
    waste = sum(remaining)
    assert len(remaining) * 6000 == parts_total + waste

def test_balance_next_fit():
    parts = expand_order(CONTROL_ORDER)
    bars = next_fit(parts, 6000)
    remaining = remainders(bars, 6000)
    parts_total = sum(parts)
    waste = sum(remaining)
    assert len(remaining) * 6000 == parts_total + waste

def test_balance_ffd():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(sorted(parts, reverse=True), 6000)
    remaining = remainders(bars, 6000)
    parts_total = sum(parts)
    waste = sum(remaining)
    assert len(remaining) * 6000 == parts_total + waste

def test_validate_rejects_part_longer_than_stock():
    with pytest.raises(ValueError, match="is bigger than"):
        validate_order({7000: 1}, 6000)

def test_validate_accepts_part_equal_to_stock():
    validate_order({6000: 1}, 6000)

def test_validate_rejects_empty_order():
    with pytest.raises(ValueError, match="Empty order"):
        validate_order({}, 6000)

def test_validate_rejects_zero_or_negative_quantity():
    with pytest.raises(ValueError, match="Quantity of parts"):
        validate_order({4000: -2}, 6000)
    with pytest.raises(ValueError, match="Quantity of parts"):
        validate_order({4000: 0}, 6000)

def test_validate_rejects_zero_or_negative_parts():
    with pytest.raises(ValueError, match="is equal or smaller than zero"):
        validate_order({-4000: 2}, 6000)
    with pytest.raises(ValueError, match="is equal or smaller than zero"):
        validate_order({0: 2}, 6000)

def test_validate_rejects_zero_or_negative_stock():
    with pytest.raises(ValueError, match="Stock length"):
        validate_order({4000: 2}, -6000)
    with pytest.raises(ValueError, match="Stock length"):
        validate_order({4000: 3}, 0)

def test_remainders():
    assert remainders([[1300, 1300], [3200]], 6000) == [3400, 2800]

def test_first_fit_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(parts, 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)

def test_ffd_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(sorted(parts, reverse=True), 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)

def test_next_fit_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = next_fit(parts, 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)

def test_no_kerf():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(sorted(parts, reverse=True), 6000)
    parts_kerf, stock_length_kerf = add_kerf(parts, 6000, 0)
    bars_kerf = first_fit(sorted(parts_kerf, reverse=True), stock_length_kerf)
    assert bars == remove_kerf(bars_kerf, 0)

def test_kerf_two_halves_need_two_bars():
    parts = [3000, 3000]
    kerf3 = 3
    kerf0 = 0
    parts3, stock_length_kerf3 = add_kerf(parts, 6000, kerf3)
    bars3 = first_fit(sorted(parts3, reverse=True), stock_length_kerf3)
    assert len(bars3) == 2
    parts0, stock_length_kerf0 = add_kerf(parts, 6000, kerf0)
    bars0 = first_fit(sorted(parts0, reverse=True), stock_length_kerf0)
    assert len(bars0) == 1

def test_kerf_exact_fit_on_boundary():
    kerf = 3
    parts = [2000, 3997]
    parts_kerf, stock_length_kerf = add_kerf(parts, 6000, kerf)
    bars = first_fit(sorted(parts_kerf, reverse=True), stock_length_kerf)
    assert len(bars) == 1

def test_kerf_full_length_part_needs_no_cut():
    kerf = 3
    parts = [6000]
    parts_kerf, stock_length_kerf = add_kerf(parts, 6000, kerf)
    bars = first_fit(sorted(parts_kerf, reverse=True), stock_length_kerf)
    assert len(bars) == 1

def test_add_remove_kerf():
    kerf = 3
    parts = expand_order(CONTROL_ORDER)
    parts_kerf, stock_length_kerf = add_kerf(parts, 6000, kerf)
    bars_kerf = first_fit(sorted(parts_kerf, reverse=True), stock_length_kerf)
    bars_no_kerf = remove_kerf(bars_kerf, kerf)
    parts_after_kerf = []
    for bar in bars_no_kerf:
        for part in bar:
            parts_after_kerf.append(part)
    assert sorted(parts_after_kerf) == sorted(parts)