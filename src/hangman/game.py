from typing import Set, Tuple


def mask_answer(answer: str) -> str:
    return "".join(
        "_" if ch.isalpha() else (" " if ch == " " else ch)
        for ch in answer
    )


def apply_guess(
    answer: str,
    masked: str,
    guess: str,
    lives: int,
    guessed: Set[str],
) -> Tuple[str, bool, int]:
    g = guess.upper()
    if not (len(g) == 1 and g.isalpha()):
        return masked, False, lives

    if g in guessed:
        return masked, False, lives
    guessed.add(g)

    if g in answer:
        out: list[str] = []
        for a, m in zip(answer, masked):
            if not a.isalpha():           # space or punctuation stays as-is
                out.append(a)
            elif a == g:                  # reveal all matches
                out.append(g)
            else:                         # keep revealed, or underscore
                out.append(m if m != "_" else "_")
        return "".join(out), True, lives

    return masked, False, lives - 1


def is_win(answer: str, masked: str) -> bool:
    for a, m in zip(answer, masked):
        if a.isalpha() and m != a:
            return False
    return True


def is_lose(lives: int) -> bool:
    return lives <= 0
