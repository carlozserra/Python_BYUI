import pytest
from unittest.mock import patch
from tkinter import Label, Button, Frame
import requests

from exchange_rate import exchange_rate, clean_result, populate_main, main

@pytest.fixture
def mock_requests_get():
    with patch('requests.get') as mock_get:
        yield mock_get

def test_exchange_rate(mock_requests_get):
    mock_response = {'USDBRL': {'code': 'USD', 'name': 'US Dollar', 'bid': 5.3}}
    mock_requests_get.return_value.json.return_value = mock_response

    view_result = Label(None, text="")
    exchange_rate(view_result)

    assert view_result.cget("text") == '\n    USD\n    US Dollar\n    Price: 5.3\n'

def test_clean_result():
    view_result = Label(None, text="Some Text")
    clean_result(view_result)

    assert view_result.cget("text") == ''

def test_populate_main():
    ex_main = Frame(None)
    populate_main(ex_main)

    assert isinstance(ex_main.winfo_children()[0], Label)
    assert isinstance(ex_main.winfo_children()[1], Button)
    assert isinstance(ex_main.winfo_children()[2], Button)
    assert isinstance(ex_main.winfo_children()[3], Label)

def test_main():
    with patch('tkinter.Tk.mainloop') as mock_mainloop:
        main()

    mock_mainloop.assert_called_once()


pytest.main(["-v", "--tb=line", "-rN", "-s", __file__])
