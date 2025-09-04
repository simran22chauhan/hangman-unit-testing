import threading
import queue
import time

from src.hangman.dictionary import (
    load_words,
    load_phrases,
    random_word,
    random_phrase,
)
from src.hangman.game import mask_answer, apply_guess, is_win, is_lose


def _timed_input(prompt: str, seconds: int) -> str | None:
    """Read input with timeout; returns None on timeout."""
    q: "queue.Queue[str]" = queue.Queue()

    def _reader() -> None:
        try:
            q.put(input(prompt).strip())
        except Exception:
            q.put("")

    t = threading.Thread(target=_reader, daemon=True)
    t.start()

    start = time.monotonic()
    while time.monotonic() - start < seconds:
        if not q.empty():
            return q.get()
        left = seconds - int(time.monotonic() - start)
        print(f"\rTime left: {left:02d}s ", end="", flush=True)
        time.sleep(1)

    print()  # newline after countdown
    return None  # timeout


def run() -> None:
    words = load_words("data/words.txt")
    phrases = load_phrases("data/phrases.txt")

    level = input(
        "Choose level: (B)asic word / (I)ntermediate phrase: "
    ).strip().upper() or "B"

    answer = random_phrase(phrases) if level.startswith("I") else random_word(words)

    lives = 6
    masked = mask_answer(answer)
    guessed = set()

    print(f"Answer length: {len(answer)} (spaces shown); Lives: {lives}")
    print(masked)

    while True:
        guess = _timed_input("Guess a letter (or Q to quit): ", 15)
        if guess is None:
            lives -= 1
            print("⏰ Time expired! -1 life.")
        elif guess.upper() in {"Q", "QUIT"}:
            print(f"Quit. The answer was: {answer}")
            break
        else:
            masked, correct, lives = apply_guess(answer, masked, guess, lives, guessed)
            print("Correct!" if correct else "Wrong!")

        print(f"Lives: {lives}")
        print(masked)

        if is_win(answer, masked):
            print(f"🎉 You solved it! Answer: {answer}")
            break
        if is_lose(lives):
            print(f"💥 You lost. Answer: {answer}")
            break


if __name__ == "__main__":
    run()
