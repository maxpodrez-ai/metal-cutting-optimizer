from platform import AndroidVer

from greedy import expand_order, first_fit, next_fit, lower_bound
CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}

def test_expand_order():
    assert expand_order({1300: 2, 800: 3}) == [1300, 1300, 800, 800, 800]

def test_first_fit_control_example():
    parts = expand_order(CONTROL_ORDER)
    remaining = first_fit(parts, 6000)
    assert len(remaining) == 10
    assert sum(remaining) == 21600

def test_next_fit_exact_fit():
    parts = expand_order({3000: 2})
    remaining = next_fit(parts, 6000)
    assert remaining == [0]

def test_first_fit_exact_fit():
    parts = expand_order({3000: 2})
    remaining = first_fit(parts, 6000)
    assert remaining == [0]

def test_ffd_control_example():
    parts = expand_order(CONTROL_ORDER)
    remaining = first_fit(sorted(parts, reverse = True), 6000)
    assert len(remaining) == 8
    assert sum(remaining) == 9600

def test_lower_bound_control_example():
    parts = expand_order(CONTROL_ORDER)
    a = lower_bound(parts, 6000)
    assert a == 7

def test_next_fit_differs_from_first_fit():
    parts = expand_order({3500: 1, 4000: 1, 2500: 1})
    assert len(next_fit(parts, 6000)) == 3
    assert len(first_fit(parts, 6000)) == 2

def test_balance_first_fit():
    parts = expand_order(CONTROL_ORDER)
    a = len(first_fit(parts, 6000))
    b = sum(parts)
    c = sum(first_fit(parts, 6000))
    assert a * 6000 == b + c

def test_balance_next_fit():
    parts = expand_order(CONTROL_ORDER)
    a = len(next_fit(parts, 6000))
    b = sum(parts)
    c = sum(next_fit(parts, 6000))
    assert a * 6000 == b + c

def test_balance_ffd():
    parts = expand_order(CONTROL_ORDER)
    a = len(first_fit(sorted(parts, reverse = True), 6000))
    b = sum(parts)
    c = sum(first_fit(sorted(parts, reverse = True), 6000))
    assert a * 6000 == b + c