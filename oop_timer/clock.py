#!/usr/bin/env python
import time

class Clock():
    def __init__(self) -> None:
        self._start: float | None = None
        self._pause: float =  0.0
        self._is_paused: bool = False

    @property
    def is_running(self) -> bool:
        return self._start is not None

    @property
    def is_paused(self) -> bool:
        return self._is_paused 

    def start(self) -> None:
        if not self.is_running:
            self._start     = time.monotonic() # Start clock
            self._is_paused = True

    def pause(self) -> None:
        if self.is_running and self._start is not None: 
            print("Pausa\n")
            self._pause += time.monotonic() - self._start
            self.isPaused  = True
            self.isRunning = False

    def show_time(self):
        if self.is_running and self._start is not None:
            return self._pause + time.monotonic() - self._start
        return self._pause
