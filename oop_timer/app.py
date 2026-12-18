import sys
from pathlib import Path
from clock import Clock
from PySide6.QtCore import Qt, QSize, Slot, Signal, QTimer, QRectF                           
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication, QLabel, QMainWindow, 
    QHBoxLayout, QVBoxLayout, QPushButton, 
    QWidget, QLineEdit)

class ClockWidget(QWidget):
    def __init__(self, clock,parent=None):
        super().__init__(parent)
        self.clock        = clock
        self.pen_width    = 15
        self.track_color  = QColor("#2E3440")
        self.text_color   = QColor("#ECEFF4")

        self.timer_mode: bool = False
        self.initial_time: float = 0.0 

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

    def switch_modes(self):
        if self.initial_time > 0:
            self.timer_mode = True
        else:
            self.timer_mode = False

    @Slot(int)
    def sum_time(self, k: int) -> None:
        if not self.clock.is_running:
            self.initial_time = max(0, self.initial_time + k * 60)
        self.sync_state()

    @Slot()
    def reset(self) -> None:
        self.initial_time = 0.0
        self.clock.reset()
        self.sync_state()

    def switch_timer_modes(self) -> float:
        self.switch_modes()
#        if self.timer_mode:
#            print("Temporizador:", self.timer_mode)
#        else: 
#            print("Temporizador:", self.timer_mode)
        return max(self.clock.elapsed_time(), 
                   (self.initial_time - self.clock.elapsed_time()))

    def format_time(self) -> str:
        min, sec  = divmod(self.switch_timer_modes(), 60)
        hour, min = divmod(min, 60)
        return '%02d:%02d:%02d' % (hour, min, sec)

class MainWindow(QMainWindow):
    signal = Signal(int)
    def __init__(self, clock,parent=None):
        super().__init__(parent)
        self.countdown = ClockWidget(clock)
        self.signal.connect(self.countdown.sum_time)
        self.clock = clock

        # Settings for the window #
        self.setWindowTitle("Pomodoro Timer")
        height = 650
        width  = 500
        self.setFixedSize(QSize(width, height))

        main_layout = QVBoxLayout()
        h_layout    = QHBoxLayout() 
        h2_layout   = QHBoxLayout() 
        v_layout    = QVBoxLayout() 

        ## Define buttons ##
        self.btn_start = QPushButton("Start timer")
        self.btn_start.clicked.connect(self._on_start_clicked) 

        self.btn_pause = QPushButton("Pause timer")
        self.btn_pause.clicked.connect(self._on_pause_clicked) 

        self.btn_reset = QPushButton("Reset timer")
        self.btn_reset.clicked.connect(self.countdown.reset) 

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

        main_layout.addLayout(h2_layout)
        h2_layout.addLayout(v_layout)
        main_layout.addWidget(self.line)

        v_layout.addWidget(self.btn_up)
        v_layout.addWidget(self.btn_down)
        h2_layout.addWidget(self.countdown, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(h_layout)

        h_layout.addWidget(self.btn_start)
        h_layout.addWidget(self.btn_pause)
        h_layout.addWidget(self.btn_reset)

        widget = QWidget()
        widget.setLayout(main_layout)

        self.setCentralWidget(widget)

    @Slot()
    def _on_start_clicked(self) -> None:
        self.clock.start()
        self.countdown.sync_state()

    @Slot()
    def _on_pause_clicked(self) -> None:
        self.clock.pause()
        self.countdown.sync_state()

#    @Slot()
#    def _on_reset_clicked(self) -> None:
#        self.clock.reset()
#        self.countdown.sync_state()

    @Slot()
    def button(self) -> None:
#        self.countdown.sum_time()
        self.countdown.sync_state()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(Path('stylesheet.qss').read_text())
    window = MainWindow(clock=Clock())
    window.show()
    sys.exit(app.exec())
