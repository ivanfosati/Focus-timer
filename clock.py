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
    def __init__(self, initial_time: int = 0) -> None:
        super().__init__()
        self._initial_time = initial_time
        self._is_finished: bool = False

    def get_initial_time(self):
        return self._initial_time 
    
    def set_initial_time(self, initial_time):
        self._initial_time += initial_time

    def is_finished(self) -> bool:
        return self._is_finished

    def get_elapsed_time(self) -> float:
        if self.is_running and self._start is not None:
            if self._initial_time <= (time.monotonic() - self._start):
                self._is_finished = True
            return self._initial_time - (time.monotonic() - self._start)
        return self._initial_time
            
#    if self.elapsed <= 0:
#        self._is_finished = True
#            print("Timer finished")





class StopWatch(Clock):
    pass
