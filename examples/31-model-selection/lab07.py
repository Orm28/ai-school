from router import mock_ask
try:
    mock_ask("unknown","test")
except ValueError:
    print("blocked")