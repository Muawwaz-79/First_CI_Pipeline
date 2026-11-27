import importlib

is_anagram = importlib.import_module("22_anagram_strings").is_anagram

def test_anagram_words():
    assert is_anagram("listen", "silent") is True

def test_non_anagram_words():
    assert is_anagram("hello", "world") is False

def test_spaces():
    assert is_anagram("rail safety", "fairy tales") is True

def test_case_insensitive():
    assert is_anagram("Listen", "Silent") is True
