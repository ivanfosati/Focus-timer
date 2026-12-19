import sys
from pathlib import Path
from clock import Clock, Timer
from PySide6.QtCore import Qt, QSize, Slot, Signal, QTimer, QRectF                           
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication, QMainWindow, 
    QHBoxLayout, QVBoxLayout, QPushButton, 
    QWidget, QLineEdit)


class MainWindow(QMainWindow):
    signal = Signal(int)
    signal_switch = Signal(bool, name="alternateMode")
    def __init__(self, clock, timer,parent=None):
        super().__init__(parent)
        self.countdown = ClockWidget(clock, timer)
#        self.signal.connect(self.countdown.sum_time)
        self.signal_switch.connect(self.countdown.)
        self.clock = clock
        self.timer = timer 

        # Settings for the window #
        self.setWindowTitle("Pomodoro Timer")
        height = 650
        width  = 500
        self.setFixedSize(QSize(width, height))

        main_layout = QVBoxLayout()
        h_layout    = QHBoxLayout() 
        h1_layout    = QHBoxLayout() 
        h2_layout   = QHBoxLayout() 
        v_layout    = QVBoxLayout() 

        ## Define buttons ##
        self.btn_start = QPushButton("Start timer")
        self.btn_reset = QPushButton("Reset timer")
        self.btn_pause = QPushButton("Pause timer")
        self.btn_timer = QPushButton("Timer")
        self.btn_stopwatch = QPushButton("Stopwatch")

#        self.btn_start.clicked.connect(self.countdown._on_start_clicked) 
#        self.btn_pause.clicked.connect(self.countdown._on_pause_clicked) 
        self.btn_reset.clicked.connect(self.countdown.reset) 


        self.btn_timer.clicked.connect(lambda _=False: self.signal_switch.emit()) 

        
        self.btn_up = QPushButton("󱨊")
        self.btn_up.clicked.connect(lambda _=False: self.signal.emit(1)) 
        self.btn_up.setFixedSize(60,40)

        self.btn_down = QPushButton("󱨉")
        self.btn_down.clicked.connect(lambda _=False: self.signal.emit(-1)) 
        self.btn_down.setFixedSize(60,40)

        self.btn_down.setObjectName("down")
        self.btn_up.setObjectName("down")

        self.line = QLineEdit()
        self.line.setPlaceholderText("study, algebra... ")

        main_layout.addLayout(h1_layout)
        main_layout.addLayout(h2_layout)

        h2_layout.addLayout(v_layout)
        main_layout.addWidget(self.line)

        v_layout.addWidget(self.btn_up)
        v_layout.addWidget(self.btn_down)
        h1_layout.addWidget(self.btn_timer)
        h1_layout.addWidget(self.btn_stopwatch)
        h2_layout.addWidget(self.countdown, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(h_layout)

        h_layout.addWidget(self.btn_start)
        h_layout.addWidget(self.btn_pause)
        h_layout.addWidget(self.btn_reset)

        widget = QWidget()
        widget.setLayout(main_layout)

        self.setCentralWidget(widget)

    def UiComponents(self):
        pass



class ClockWidget(QWidget):
    def __init__(self, clock, timer):
        super().__init__()
        self.pen_width    = 15
        self.track_color  = QColor("#2E3440")
        self.text_color   = QColor("#ECEFF4")
        self.clock = clock
        self.timer = timer 

        self.setMinimumSize(250, 250)

        self.timer = QTimer(self)
        self.timer.setInterval(100)  # cada 50 ms
        self.timer.timeout.connect(self._tick)

    def sync_state(self) -> None:
        if self.clock.is_running and not self.timer.isActive():
            self.timer.start()
        elif not self.clock.is_running and self.timer.isActive():
            self.timer.stop()
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        side = min(self.width(), self.height()) - self.pen_width * 2

        x = (self.width() - side)/2
        y = (self.height() - side)/2
        rect = QRectF(x, y, side, side)

        track_pen = QPen(self.track_color, self.pen_width)
        track_pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(track_pen)
        painter.drawEllipse(rect)

        font = QFont("Sans Serif", int(side * 0.18))
        painter.setFont(font)
        painter.setPen(self.text_color)

        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self.format_time())

    def _tick(self) -> None:
        self.update()

    @Slot()
    def reset(self) -> None:
        self.initial_time = 0.0
        self.clock.reset()
        self.sync_state()

    @Slot()
    def on_clicked_start(self) -> None:
        pass

    @Slot()
    def on_clicked_pause(self) -> None:
        pass

    def switch_state(self):
        pass

    def setup_timer(self) -> float:
        return self.clock.get_elapsed_time()

    @Slot()
    def buttons_switch_modes(self):
        pass

        



    def format_time(self) -> str:
        min, sec  = divmod(self.setup_timer(), 60)
        hour, min = divmod(min, 60)
        return '%02d:%02d:%02d' % (hour, min, sec)




if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(Path('stylesheet.qss').read_text())
    window = MainWindow(clock=Clock(), timer=Timer())
    window.show()
    sys.exit(app.exec())
