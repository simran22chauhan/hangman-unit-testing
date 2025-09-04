from typing import Callable


class Countdown:
    def __init__(self, seconds: int, now: Callable[[], float]):
        self._start = now()
        self._seconds = seconds
        self._now = now

    def remaining(self) -> int:
        left = int(round(self._seconds - (self._now() - self._start)))
        return max(left, 0)

    def expired(self) -> bool:
        return self.remaining() <= 0
