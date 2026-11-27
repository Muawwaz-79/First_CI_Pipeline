import importlib

merge_sorted_lists = importlib.import_module("24_merge_sorted_lists").merge_sorted_lists

def test_merge_two_lists():
    assert merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]

def test_both_empty():
    assert merge_sorted_lists([], []) == []

def test_first_empty():
    assert merge_sorted_lists([], [1, 2]) == [1, 2]

def test_duplicate_values():
    assert merge_sorted_lists([1, 2], [2, 3]) == [1, 2, 2, 3]
