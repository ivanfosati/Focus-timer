import sys
from pathlib import Path
from clock import Clock, Timer
from PySide6.QtCore import Qt, QSize, Slot, Signal, QTimer, QRectF                           
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication, QMainWindow, 
    QHBoxLayout, QVBoxLayout, 
    QPushButton, QWidget, QLineEdit)


class MainWindow(QMainWindow):
    signal = Signal(int)
    signal_switch = Signal(bool, name="alternateMode")
    def __init__(self, clock, timer,parent=None):
        super().__init__(parent)
        self.countdown = ClockWidget(clock, timer)
        self.clock = clock
        self.timer = timer 

        # Signals
        self.signal.connect(self.countdown.set_duration)
        self.signal_switch.connect(self.buttons)

        # Settings for the window #
        self.setWindowTitle("Pomodoro Timer")
        height = 650
        width  = 500
        self.setFixedSize(QSize(width, height))

        main_layout = QVBoxLayout()
        basic_btns_Hlayout    = QHBoxLayout() 
        switch_Hlayout   = QHBoxLayout() 
        clock_Hlayout   = QHBoxLayout() 

        ## Define buttons ##
        self.btn_start = QPushButton("Start timer")
        self.btn_reset = QPushButton("Reset timer")
        self.btn_pause = QPushButton("Pause timer")
        self.btn_timer = QPushButton("Timer")
        self.btn_stopwatch = QPushButton("Stopwatch")

        self.btn_start.clicked.connect(self.countdown.on_clicked_start) 
        self.btn_pause.clicked.connect(self.countdown.on_clicked_pause) 
        self.btn_reset.clicked.connect(self.countdown.reset) 

        self.btn_timer.clicked.connect(lambda _=False: self.signal_switch.emit(True)) 
        self.btn_stopwatch.clicked.connect(lambda _=False: self.signal_switch.emit(False)) 
        self.btn_timer.setFixedSize(80,40)
        self.btn_stopwatch.setFixedSize(80,40)
        self.btn_timer.setObjectName("switch")
        self.btn_stopwatch.setObjectName("switch")

        btn_height = 35
        btn_width  = 45
        self.btn_up = QPushButton("󱨊")
        self.btn_up.clicked.connect(lambda _=False: self.signal.emit(1)) 
        self.btn_up.setFixedSize(btn_width, btn_height)

        self.btn_down = QPushButton("󱨉")
        self.btn_down.clicked.connect(lambda _=False: self.signal.emit(-1)) 
        self.btn_down.setFixedSize(btn_width, btn_height)

        self.btn_down.setObjectName("down")
        self.btn_up.setObjectName("down")

        self.line = QLineEdit()
        self.line.setPlaceholderText("study, algebra... ")

        main_layout.addLayout(switch_Hlayout)
        main_layout.addLayout(clock_Hlayout)

        clock_Hlayout.addLayout(self.add_time_btns_Vlayout)
        main_layout.addWidget(self.line)

        switch_Hlayout.addWidget(self.btn_timer, alignment=Qt.AlignmentFlag.AlignRight)
        switch_Hlayout.addWidget(self.btn_stopwatch, alignment=Qt.AlignmentFlag.AlignLeft)
        clock_Hlayout.addWidget(self.countdown, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(basic_btns_Hlayout)

        basic_btns_Hlayout.addWidget(self.btn_start)
        basic_btns_Hlayout.addWidget(self.btn_pause)
        basic_btns_Hlayout.addWidget(self.btn_reset)

        widget = QWidget()
        widget.setLayout(main_layout)

        self.setCentralWidget(widget)
        self.buttons()

    @Slot(bool)
    def buttons(self, switch: bool = True):
        if switch:
            self.TimerUi()
            self.countdown.buttons_trigger_switch(switch)
            self.btn_timer.setEnabled(False)
            self.btn_stopwatch.setEnabled(True)
        else:
            self.StopWatchUi()
            self.countdown.buttons_trigger_switch(switch)
            self.btn_stopwatch.setEnabled(False)
            self.btn_timer.setEnabled(True)


    def TimerUi(self):
        self.setStyleSheet("QMainWindow {background-color: #1B2028;}")
        self.add_time_btns_Vlayout.addWidget(self.btn_up,alignment=Qt.AlignmentFlag.AlignBottom)
        self.add_time_btns_Vlayout.addWidget(self.btn_down,alignment=Qt.AlignmentFlag.AlignTop)
    def StopWatchUi(self):
        self.setStyleSheet("""QMainWindow {background-color: #F4F0EB;} 
                            QPushButton#switch {background-color: #EC5F0A;} 
                            QPushButton#switch:!enabled {background-color: #F93827;} 
                            QPushButton {background-color: #EC5F0A; color: black;}
                            QLineEdit {background-color: #EC5F0A;} 
                            QWidget {color: black; } 


                           """)
    def BasicUi(self):
        pass

class ClockWidget(QWidget):
    def __init__(self, clock, timer):
        super().__init__()
        self.pen_width    = 18
        self.track_color  = QColor("#2E3440") 
        self.progress_color = QColor("#5E81AC")
        self.text_color   = QColor("#ECEFF4")
        self.clock        = clock
        self.timer        = timer 
        self.mode_timer: bool = True

        self.setMinimumSize(300,300)

        self.qt_timer = QTimer(self)
        self.qt_timer.setInterval(50)  # cada 50 ms
        self.qt_timer.timeout.connect(self._tick)

    def is_mode_timer(self) -> bool:
        return self.mode_timer

    def _set_mode_timer(self, mode_timer:bool) -> bool:
        self.mode_timer = mode_timer
        return self.mode_timer

    def sync_state(self) -> None:
        if (self.clock.is_running or self.timer.is_running) and not self.qt_timer.isActive():
            self.qt_timer.start()
        elif not (self.clock.is_running or self.timer.is_running) and self.qt_timer.isActive():
            self.qt_timer.stop()
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        side = min(self.width(), self.height()) - self.pen_width * 2

        x = (self.width() - side) / 2
        y = (self.height() - side) / 2
        rect = QRectF(x, y, side, side)

        track_pen = QPen(self.track_color, self.pen_width)
        track_pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(track_pen)
        painter.drawEllipse(rect)

        # arco de progreso
        fraction = self.timer.remaining_sec / self.timer.total_sec

        start_angle = 90*16
        span_angle = int(-360 * 16 * fraction)

        if span_angle != 0:
            progress_pen = QPen(self.progress_color, self.pen_width)
            progress_pen.setCapStyle(Qt.RoundCap)
            painter.setPen(progress_pen)
            painter.drawArc(rect, start_angle, span_angle)

        font = QFont("Sans Serif", int(side * 0.15), QFont.Bold)
        painter.setFont(font)
        painter.setPen(self.text_color)

        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self._format_time())

    def _tick(self) -> None:
        self.update()

    @Slot()
    def reset(self) -> None:
        self.initial_time = 0.0
        self.clock.reset()
        self.sync_state()

    @Slot()
    def on_clicked_start(self) -> None:
        if self.is_mode_timer():
            self.timer.start()
        else:
            self.clock.start()
        self.sync_state()

    @Slot()
    def on_clicked_pause(self) -> None:
        if self.is_mode_timer():
            self.timer.pause()
        else:
            self.clock.pause()
        self.sync_state()

    @Slot(int)
    def set_duration(self, sign: int):
        init = 4
        if self.is_mode_timer:
            self.timer.set_initial_time(init * sign)

    def switch_state(self):
        pass

    def buttons_trigger_switch(self, switch: bool = False) -> None:
        self._set_mode_timer(switch)


    def setup_timer(self) -> float:
        if not self.is_mode_timer():
            self.sync_state()
            return self.clock.get_elapsed_time()
        self.sync_state()
        return self.timer.get_elapsed_time()


    def _format_time(self) -> str:
        min, sec  = divmod(self.setup_timer(), 60)
        hour, min = divmod(min, 60)
        return '%02d:%02d:%02d' % (hour, min, sec)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(Path('stylesheet.qss').read_text())
    window = MainWindow(clock=Clock(), timer=Timer())
    window.show()
    sys.exit(app.exec())
