from src.hangman.timer import Countdown


class FakeClock:
    def __init__(self, start: int = 0) -> None:
        self.t = start

    def now(self) -> int:
        return self.t

    def advance(self, s: int) -> None:
        self.t += s


def test_countdown_expires_after_15s():
    clk = FakeClock()
    c = Countdown(seconds=15, now=clk.now)
    assert c.remaining() == 15
    clk.advance(10)
    assert c.remaining() == 5
    assert c.expired() is False
    clk.advance(6)
    assert c.expired() is True
