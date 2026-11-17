def bar_segments(bars, stock_length):
    segments = []
    for number, parts in enumerate(bars, start=1):
        start = 0
        end = 0
        remainder = stock_length - sum(parts)
        for part in parts:
            end += part
            segments.append({'bar': number, 'start': start, 'end': end, 'length': part, 'kind': 'part'})
            start += part
        if remainder > 0:
            segments.append({'bar': number, 'start': start, 'end': stock_length, 'length': remainder,
                         'kind': 'remainder'})
    return segments