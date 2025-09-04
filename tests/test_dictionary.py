from src.hangman.dictionary import load_words, load_phrases, random_word, random_phrase


def test_load_words_non_empty():
    words = load_words("data/words.txt")
    assert len(words) > 0
    assert all(w.isalpha() for w in words)


def test_load_phrases_non_empty():
    phrases = load_phrases("data/phrases.txt")
    assert len(phrases) > 0


def test_random_word_is_from_dict():
    words = load_words("data/words.txt")
    w = random_word(words, seed=123)
    assert w in words


def test_random_phrase_is_from_dict():
    phrases = load_phrases("data/phrases.txt")
    p = random_phrase(phrases, seed=123)
    assert p in phrases
