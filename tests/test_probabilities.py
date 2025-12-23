from collections import Counter
from src.probabilities import normalize

def test_normalize_basic():
    probs = normalize(Counter({"dog": 2, "cat": 1}))
    assert probs["dog"] == 2 / 3
    assert probs["cat"] == 1 / 3

def test_normalize_empty():
    assert normalize(Counter()) == {}



from src.predict import predict_sample

def test_predict_sample_single_option():
    dist = {"dog": 1.0}
    assert predict_sample(dist) == "dog"
