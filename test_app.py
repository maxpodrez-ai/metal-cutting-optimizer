from streamlit.testing.v1 import AppTest

def test_app_starts_with_no_errors():
    at = AppTest.from_file('app.py', default_timeout=60)
    at.run()
    assert not at.exception

def test_calculate_control_order():
    at = AppTest.from_file('app.py', default_timeout=60)
    at.run()
    at.button[0].click().run()
    assert not at.exception
    assert at.metric[0].value == '7'
