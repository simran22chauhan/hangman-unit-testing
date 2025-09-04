import random
from typing import List


def _clean_line(s: str) -> str:
    return s.strip().upper()


def load_words(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        items = [_clean_line(x) for x in f if _clean_line(x)]
    # Words must be pure letters
    return [x for x in items if x.isalpha()]


def load_phrases(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        items = [_clean_line(x) for x in f if _clean_line(x)]
    # Phrases can contain spaces
    return items


def random_word(words: List[str], seed: int | None = None) -> str:
    rng = random.Random(seed)
    return rng.choice(words)


def random_phrase(phrases: List[str], seed: int | None = None) -> str:
    rng = random.Random(seed)
    return rng.choice(phrases)
