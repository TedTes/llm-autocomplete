from src.ngram_counts import build_bigram_counts

def test_bigram_counts_basic():
    tokens = ["the", "dog", "barks"]
    counts = build_bigram_counts(tokens)

    assert counts["the"]["dog"] == 1
    assert counts["dog"]["barks"] == 1

def test_bigram_counts_repetition():
    tokens = ["the", "dog", "the", "dog"]
    counts = build_bigram_counts(tokens)

    assert counts["the"]["dog"] == 2
    assert counts["dog"]["the"] == 1
