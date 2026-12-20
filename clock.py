#!/usr/bin/env python
import time

class Clock():
    def __init__(self) -> None:
        self._start: float | None = None
        self.elapsed: float =  0.0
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
            self.elapsed  += time.monotonic() - self._start
            self._start     = None
            self._is_paused = True

    def reset(self) -> None:
        self._start     = None
        self.elapsed   = 0.0
        self._is_paused = False

    def get_elapsed_time(self) -> float:
        if self.is_running and self._start is not None:
            return self.elapsed + (time.monotonic() - self._start)
        return self.elapsed

class Timer(Clock):
    def __init__(self, initial_seconds: int = 30) -> None:
        super().__init__()
        self.total_sec = max(1, initial_seconds) 
        self.remaining_sec = self.total_sec
        self._is_finished: bool = False

    def get_initial_time(self) -> int:
        return self.total_sec 
    
    def set_initial_time(self, initial_seconds) -> None:
        self.total_sec += initial_seconds 

    def is_finished(self) -> bool:
        if self.remaining_sec <= 0:
            self._is_finished = False 
            print(f"Is timer finished: {self._is_finished}")
            return self._is_finished

    def get_elapsed_time(self) -> float:
        if self.is_running and self._start is not None:
            if self.total_sec <= (time.monotonic() - self._start):
                self._is_finished = True
            return self.total_sec - (time.monotonic() - self._start)
        return self.total_sec
            
#    if self.elapsed <= 0:
#        self._is_finished = True
#            print("Timer finished")





class StopWatch(Clock):
    pass
