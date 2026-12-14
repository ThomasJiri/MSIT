import pytest
from wordcount import count_word_matches


@pytest.mark.parametrize('text, target, expected', [
    ("The cat sat on the mat", "cat", 1),
    ("Dog dog DOG dOg", "dog", 4),
    ("Hello World", "world", 1),
    ("hello hello HELLO", "hello", 3),
    ("No matches here", "yes", 0),
    ("catcat cat catdog", "cat", 1),
    ("a a a",  "a", 3)
])

def test_count_word_matches1(text, target, expected):
    assert count_word_matches(text, target) == expected

@pytest.fixture
def edge_cases():
    return [
        ("", "word", 0),
        ("hello world", "", 0),
        ("", "", 0),
        ("hello   world", "world", 1),
        (" cat ", "cat", 1),
        ("cat,dog cat", "cat", 1),
        ("x y z", "x", 1),
    ]

def test_count_word_matches2( edge_cases):
    for text, target, expected in edge_cases:
        assert count_word_matches(text, target) == expected

@pytest.fixture
def invalid_inputs():
    return [
        (None, "word", 0),
        ("hello world", None, 0),
        (123, "word", AttributeError),
        ("hello world", 456, AttributeError),
        (["hello", "world"], "world", AttributeError),
        ("hello world", ["world"], AttributeError),
    ]

def test_count_word_matches3( invalid_inputs):
    for text, target, expected in invalid_inputs:
        if isinstance(expected, type) and issubclass(expected, Exception):
            with pytest.raises(expected):
                count_word_matches(text, target)

        else:
            assert count_word_matches(text, target) == expected