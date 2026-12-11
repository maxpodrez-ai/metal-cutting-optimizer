import altair as alt
import pandas as pd
import streamlit as st
from cutting_plan import bar_segments
from greedy import validate_order, expand_order, waste_stats, first_fit_decreasing, cut_with_kerf
from optimizer import optimal_cut

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
st.title('Metal Cutting Optimizer')
st.write('Finds a cutting plan with minimal waste and compares it with simple greedy methods.')
initial_rows = []
for length, quantity in CONTROL_ORDER.items():
    initial_rows.append({'length': length, 'quantity': quantity})
stock_length = st.number_input(label='Stock length, mm', min_value=1, step=100, value=6000)
kerf = st.number_input(label='Saw kerf, mm', min_value=0, step=1, value=3)
rows = st.data_editor(initial_rows, num_rows='dynamic')
st.caption('To delete a row, click the empty cell to its left, then the trash icon above the table.')
order = {}

for row in rows:
    if row['length'] is None or row['quantity'] is None:
        continue
    length = row['length']
    quantity = row['quantity']
    order[length] = order.get(length, 0) + quantity

try:
    validate_order(order, stock_length)
except ValueError as e:
    st.error(e)
    st.stop()

if st.button('Calculate'):
    parts = expand_order(order)
    ffd_bars = cut_with_kerf(first_fit_decreasing, parts, stock_length, kerf)
    optimal_bars = cut_with_kerf(optimal_cut, parts, stock_length, kerf)
    waste_opt_mm, waste_opt_pct = waste_stats(optimal_bars, stock_length)
    waste_ffd_mm, waste_ffd_pct = waste_stats(ffd_bars, stock_length)
    col1, col2, col3 = st.columns(3)
    col1.metric('Bars', len(optimal_bars), delta=len(optimal_bars) - len(ffd_bars), delta_color='inverse')
    col2.metric('Waste, %', f'{waste_opt_pct:.1f}', delta=f'{waste_opt_pct - waste_ffd_pct:.1f}',
                delta_color='inverse', help='Remainders plus metal lost in saw cuts (kerf), as a share of all bars used.')
    col3.metric('Saved metal, mm', waste_ffd_mm - waste_opt_mm)
    opt_bars_list = []
    segments = bar_segments(optimal_bars, stock_length, kerf)
    for number, bar in enumerate(optimal_bars, start=1):
        used = sum(bar)
        remainder = 0
        kerf_total = 0
        for segment in segments:
            if segment['bar'] == number and segment['kind'] == 'remainder':
                remainder = segment['length']
            if segment['bar'] == number and segment['kind'] == 'kerf':
                kerf_total += segment['length']
        row = {'Bar': number, 'Parts, mm': ' + '.join(str(part) for part in bar),
               'Used, mm': used, 'Kerf, mm': kerf_total, 'Remainder, mm': remainder}
        opt_bars_list.append(row)
    st.dataframe(opt_bars_list, hide_index=True)
    base = (alt.Chart(alt.Data(values=segments))
             .encode(x=alt.X('start:Q', title='Position, mm'), x2='end:Q',
                     y=alt.Y('bar:O', title='Bar'),
                     tooltip=['bar:O', 'length:Q', 'kind:N', 'start:Q', 'end:Q']))
    layer_part = (base.transform_filter(alt.datum.kind == 'part')
                  .mark_bar(stroke='black', strokeWidth=1)
                  .encode(color=alt.Color('length:N', title='Length, mm')))
    layer_remainder = (base.transform_filter(alt.datum.kind == 'remainder')
                       .mark_bar(color='lightgray', stroke='black', strokeWidth=1))
    layer_kerf = (base.transform_filter(alt.datum.kind == 'kerf')
                  .mark_bar(color='dimgray', stroke='black', strokeWidth=1))
    chart = layer_part + layer_remainder + layer_kerf
    st.altair_chart(chart)
    st.download_button(label='Download cutting plan (CSV)', data=pd.DataFrame(segments).to_csv(index=False, sep=';'),
                       file_name='cutting_plan.csv', mime='text/csv', on_click='ignore')
