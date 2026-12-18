#!/usr/bin/env python
import time

class Clock():
    def __init__(self) -> None:
        self._start: float | None = None
        self._elapsed: float =  0.0
        self._is_paused: bool = False

    @property
    def is_running(self) -> bool:
        return self._start is not None

    @property
    def is_paused(self) -> bool:
        return self._is_paused 

    def start(self) -> None:
        if not self.is_running:
            self._start = time.monotonic() # Start clock

    def pause(self) -> None:
        if self.is_running and self._start is not None:
            self._elapsed  += time.monotonic() - self._start
            self._start     = None
            self._is_paused = True

    def reset(self) -> None:
        self._start     = None
        self._elapsed   = 0.0
        self._is_paused = False

    def elapsed_time(self) -> float:
        if self.is_running and self._start is not None:
            return self._elapsed + (time.monotonic() - self._start)
        return self._elapsed
