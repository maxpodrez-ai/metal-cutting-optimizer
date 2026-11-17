from cutting_plan import bar_segments
from optimizer import optimal_cut
from greedy import expand_order
import pytest

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
STOCK_LENGTH = 6000

def test_bar_segments_control():
    assert bar_segments([[3200, 1900]], STOCK_LENGTH) == [{'bar': 1, 'start': 0, 'end': 3200, 'length': 3200,
                                                                'kind': 'part'}, {'bar': 1, 'start': 3200, 'end': 5100,
                                                                                  'length': 1900, 'kind': 'part'}, {
        'bar': 1, 'start': 5100, 'end': 6000, 'length': 900, 'kind': 'remainder'}]

def test_bar_segments_no_remainder():
    i = 0
    for bar in bar_segments([[3000, 3000]], STOCK_LENGTH):
        if bar['kind'] == 'remainder':
            i = 1
    assert len(bar_segments([[3000, 3000]], STOCK_LENGTH)) == 2
    assert not i

def test_bar_segments_no_gaps():
    start = []
    end = []
    bars = optimal_cut(expand_order(CONTROL_ORDER), STOCK_LENGTH)
    segments = bar_segments(bars, STOCK_LENGTH)
    for i in range(1, len(bars) + 1):
        start.append(0)
        end.append(0)
        for j in segments:
            if i == j['bar']:
                if j['start'] == 0:
                    start[i-1] += 1
                if j['end'] == STOCK_LENGTH:
                    end[i-1] += 1
    assert sum(start) == len(bars)
    assert sum(end) == len(bars)



