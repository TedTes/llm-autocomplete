from src import tokenize

def test_tokenize_basic():
    assert tokenize("Hello, world!") == ["hello", ",", "world", "!"]

def test_tokenize_apostrophe_and_numbers():
    # Simple rule: apostrophes split (we'll refine later if desired)
    assert tokenize("I'm 42.") == ["i", "'", "m", "42", "."]