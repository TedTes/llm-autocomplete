import re
from typing import List

_TOKEN_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)
def tokenize(text:str) -> List[str]:
    """
    Minimal tokenizer:
    - lowercases
    - splits into words and punctuation tokens
    Example: "Hello, world!" -> ["hello", ",", "world", "!"]
    """
    return _TOKEN_RE.findall(text.lower())

    