from src.predict import predict_greedy

def test_predict_greedy():
    dist = {"dog": 0.7, "cat": 0.3}
    assert predict_greedy(dist) == "dog"

def test_predict_greedy_empty():
    assert predict_greedy({}) is None
