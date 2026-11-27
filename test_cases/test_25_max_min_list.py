import importlib
import pytest

find_max_min = importlib.import_module("25_max_min_list").find_max_min

def test_positive_numbers():
    assert find_max_min([3, 1, 9, 2]) == (9, 1)

def test_single_number():
    assert find_max_min([7]) == (7, 7)

def test_negative_numbers():
    assert find_max_min([-3, -1, -9]) == (-1, -9)

def test_empty_list_raises_error():
    with pytest.raises(ValueError):
        find_max_min([])
