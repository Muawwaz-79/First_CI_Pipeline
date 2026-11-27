import importlib

bubble_sort = importlib.import_module("23_sort_without_sort").bubble_sort

def test_sort_numbers():
    assert bubble_sort([4, 2, 1, 3]) == [1, 2, 3, 4]

def test_empty_list():
    assert bubble_sort([]) == []

def test_single_item():
    assert bubble_sort([5]) == [5]

def test_original_list_unchanged():
    values = [3, 1, 2]
    bubble_sort(values)
    assert values == [3, 1, 2]
