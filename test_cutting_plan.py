from cutting_plan import bar_segments
from optimizer import optimal_cut
from greedy import expand_order, cut_with_kerf

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
STOCK_LENGTH = 6000

def check_joints(segments, bar_count):
    for j in range(bar_count):
        bar_segs = []
        for segment in segments:
            if segment['bar'] == j + 1:
                if not bar_segs:
                    assert segment['start'] == 0
                else:
                    assert segment['start'] == bar_segs[-1]['end']
                bar_segs.append(segment)
                assert bar_segs[-1]['end'] - bar_segs[-1]['start'] == bar_segs[-1]['length']
        assert bar_segs[-1]['end'] == STOCK_LENGTH

def test_bar_segments_control():
    expected = [{'bar': 1, 'start': 0, 'end': 3200, 'length': 3200, 'kind': 'part'},
                {'bar': 1, 'start': 3200, 'end': 5100, 'length': 1900, 'kind': 'part'},
                {'bar': 1, 'start': 5100, 'end': 6000, 'length': 900, 'kind': 'remainder'}]
    assert bar_segments([[3200, 1900]], STOCK_LENGTH) == expected


def test_bar_segments_no_remainder():
    expected = [{'bar': 1, 'start': 0, 'end': 3000, 'length': 3000, 'kind': 'part'},
                {'bar': 1, 'start': 3000, 'end': 6000, 'length': 3000, 'kind': 'part'}]
    assert bar_segments([[3000, 3000]], STOCK_LENGTH) == expected


def test_bar_segments_no_gaps():
    bars = optimal_cut(expand_order(CONTROL_ORDER), STOCK_LENGTH)
    segments = bar_segments(bars, STOCK_LENGTH)
    check_joints(segments, len(bars))


def test_all_parts():
    order = expand_order(CONTROL_ORDER)
    bars = optimal_cut(order, STOCK_LENGTH)
    segments = bar_segments(bars, STOCK_LENGTH)
    list_length = []
    for segment in segments:
        if segment['kind'] == 'part':
            list_length.append(segment['length'])
    assert sorted(list_length) == sorted(order)

def test_bar_segments_kerf3():
    expected = [{'bar': 1, 'start': 0, 'end': 3200, 'length': 3200, 'kind': 'part'},
                {'bar': 1, 'start': 3200, 'end': 3203, 'length': 3, 'kind': 'kerf'},
                {'bar': 1, 'start': 3203, 'end': 5103, 'length': 1900, 'kind': 'part'},
                {'bar': 1, 'start': 5103, 'end': 5106, 'length': 3, 'kind': 'kerf'},
                {'bar': 1, 'start': 5106, 'end': 6000, 'length': 894, 'kind': 'remainder'}]
    assert bar_segments([[3200, 1900]], STOCK_LENGTH, 3) == expected

def test_bar_segments_kerf3_no_remainder():
    expected = [{'bar': 1, 'start': 0, 'end': 2000, 'length': 2000, 'kind': 'part'},
                {'bar': 1, 'start': 2000, 'end': 2003, 'length': 3, 'kind': 'kerf'},
                {'bar': 1, 'start': 2003, 'end': 6000, 'length': 3997, 'kind': 'part'}]
    assert bar_segments([[2000, 3997]], STOCK_LENGTH, 3) == expected

def test_bar_segments_kerf3_leftover_smaller_than_kerf():
    expected = [{'bar': 1, 'start': 0, 'end': 5998, 'length': 5998, 'kind': 'part'},
                {'bar': 1, 'start': 5998, 'end': 6000, 'length': 2, 'kind': 'kerf'}]
    assert bar_segments([[5998]], STOCK_LENGTH, 3) == expected

def test_bar_segments_optimal_cut_no_gaps_with_kerf():
    bars = cut_with_kerf(optimal_cut, expand_order(CONTROL_ORDER), STOCK_LENGTH, 3)
    segments = bar_segments(bars, STOCK_LENGTH, 3)
    check_joints(segments, len(bars))
