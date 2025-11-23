from main import process_data

def test_process_data_valid():
    assert process_data("valid_data") is True

def test_process_data_empty():
    assert process_data("") is False