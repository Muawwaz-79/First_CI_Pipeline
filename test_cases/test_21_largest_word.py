import importlib
import pytest

largest_word = importlib.import_module("21_largest_word").largest_word

def test_normal_sentence():
    assert largest_word("Python is a programming language") == "programming"

def test_punctuation():
    assert largest_word("Hello, wonderful world!") == "wonderful"

def test_equal_length_words():
    assert largest_word("cat dog") == "cat"

def test_empty_sentence():
    assert largest_word("") == ""
