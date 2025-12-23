from typing import Dict, Optional
import random

def predict_greedy(dist: Dict[str, float]) -> Optional[str]:
    """
    Return the token with highest probability.
    """
    if not dist:
        return None
    return max(dist.items(), key=lambda x: x[1])[0]



def predict_sample(dist: Dict[str, float]) -> Optional[str]:
    """
    Sample a token according to its probability.
    """
    if not dist:
        return None

    tokens = list(dist.keys())
    probs = list(dist.values())

    return random.choices(tokens, weights=probs, k=1)[0]
