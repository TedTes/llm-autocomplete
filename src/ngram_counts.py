from collections import Counter, defaultdict
from typing import List, Dict

def build_bigram_counts(tokens: List[str]) -> Dict[str, Counter]:
    """
    Count how often each token is followed by another token.
    Example:
        ["the", "dog", "barks"]
        => {"the": {"dog": 1}, "dog": {"barks": 1}}
    """
    counts = defaultdict(Counter)

    for prev, nxt in zip(tokens, tokens[1:]):
        counts[prev][nxt] += 1

    return counts


print(build_bigram_counts(["the","dog","the","dog"]))