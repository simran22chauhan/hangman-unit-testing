from src.hangman.game import apply_guess, is_win, is_lose


def test_wrong_guess_loses_life():
    out, correct, lives = apply_guess("TEST", "____", "Z", 5, set())
    assert lives == 4
    assert correct is False
    assert out == "____"


def test_win_condition_all_revealed():
    assert is_win(answer="HI", masked="HI") is True
    assert is_win(answer="HI", masked="H_") is False


def test_lose_condition_zero_lives():
    assert is_lose(lives=0) is True
    assert is_lose(lives=1) is False
