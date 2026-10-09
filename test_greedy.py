from greedy import expand_order, first_fit, next_fit, lower_bound, validate_order, remainders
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
    bars = first_fit(sorted(parts, reverse = True), 6000)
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
    bars = first_fit(sorted(parts, reverse = True), 6000)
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

def collect_parts(bars):
    parts = expand_order(CONTROL_ORDER)
    assembled = []
    for bar in bars:
        assembled.extend(bar)
    return assembled

def test_first_fit_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(parts, 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)

def test_ffd_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = first_fit(sorted(parts, reverse = True), 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)

def test_next_fit_keeps_all_parts():
    parts = expand_order(CONTROL_ORDER)
    bars = next_fit(parts, 6000)
    assembled = collect_parts(bars)
    assert sorted(assembled) == sorted(parts)