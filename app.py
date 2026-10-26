import streamlit as st
from greedy import validate_order

CONTROL_ORDER = {1300: 6, 1900: 6, 3200: 6}
st.title('Metal Cutting Optimizer')
st.write('Finds a cutting plan with minimal waste and compares it with simple greedy methods.')
initial_rows = []
for length, quantity in CONTROL_ORDER.items():
    initial_rows.append({'length': length, 'quantity': quantity})
stock_length = st.number_input(label='Stock Length, mm', min_value=1, step=100, value=6000)
st.write(f"Stock length: {stock_length} mm")
rows = st.data_editor(initial_rows, num_rows="dynamic")
order = {}
for row in rows:
    if row["length"] is None or row["quantity"] is None:
        continue
    length = row["length"]
    quantity = row["quantity"]
    order[length] = order.get(length, 0) + quantity
st.write(order)
try:
    validate_order(order, stock_length)
except ValueError as e:
    st.error(f'{e}')
    st.stop()

