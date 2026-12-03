def bar_segments(bars, stock_length, kerf=0):
    segments = []
    for number, parts in enumerate(bars, start=1):
        start = 0
        for part in parts:
            segments.append({'bar': number, 'start': start, 'end': start + part, 'length': part, 'kind': 'part'})
            start += part
            if start < stock_length and kerf > 0:
                cut = min(kerf, stock_length - start)
                segments.append({'bar': number, 'start': start, 'end': start + cut, 'length': cut, 'kind': 'kerf'})
                start += cut
        if stock_length - start > 0:
            segments.append({'bar': number, 'start': start, 'end': stock_length, 'length': stock_length - start,
                         'kind': 'remainder'})
    return segments
