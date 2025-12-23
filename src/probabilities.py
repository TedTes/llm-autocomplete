from collections import Counter
from typing import Dict,Mapping

def normalize(counter: Counter) -> Dict[str, float]:
    """
    Convert token counts into probabilities.
    Example: Counter({"dog": 2, "cat": 1}) -> {"dog": 2/3, "cat": 1/3}
    """
    total = sum(counter.values())
    if total == 0:
        return {}
    return {tok: cnt / total for tok, cnt in counter.items()}



def conditional_distribution(bigram_counts: Mapping[str, Counter], prev: str) -> Dict[str, float]:
    """
    Return p(next | prev) as a dict of probabilities.
    """
    counter = bigram_counts.get(prev)
    if not counter:
        return {}
    return normalize(counter)
