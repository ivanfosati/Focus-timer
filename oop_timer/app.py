import sys
from pathlib import Path
from clock import Clock
from PySide6.QtCore import Qt, QSize, Slot, QTimer, QRectF                           
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication, QLabel, QMainWindow, 
    QHBoxLayout, QVBoxLayout, QPushButton, 
    QWidget, QLineEdit)


class MainWindow(QMainWindow):
    def __init__(self, clock,parent=None):
        super().__init__(parent)
        self.clock = clock
        height = 650
        width  = 500

        # Settings for the window #
        self.setWindowTitle("Pomodoro Timer")
        self.setFixedSize(QSize(width, height))

        self.countdown = CircularWidget(clock)

        main_layout = QVBoxLayout()
        h_layout    = QHBoxLayout() 

        ## Define buttons ##
        self.btn_start = QPushButton("Start timer")
        self.btn_start.clicked.connect(self._on_start_clicked) 

        self.btn_pause = QPushButton("Pause timer")
        self.btn_pause.clicked.connect(self._on_pause_clicked) 

        self.btn_reset = QPushButton("Reset timer")
        self.btn_reset.clicked.connect(self._on_reset_clicked) 

        self.line = QLineEdit()
        self.line.setPlaceholderText("study, algebra... ")

        main_layout.addWidget(self.countdown, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.line)
        main_layout.addLayout(h_layout)

        h_layout.addWidget(self.btn_start)
        h_layout.addWidget(self.btn_pause)
        h_layout.addWidget(self.btn_reset)

        widget = QWidget()
        widget.setLayout(main_layout)

        self.setCentralWidget(widget)

    def _on_start_clicked(self):
        self.clock.start()
        self.countdown.sync_state()

    def _on_pause_clicked(self):
        self.clock.pause()
        self.countdown.sync_state()

    def _on_reset_clicked(self):
        self.clock.reset()
        self.countdown.sync_state()

class CircularWidget(QWidget):
    def __init__(self, clock,parent=None):
        super().__init__(parent)
        self.clock       = clock
        self.pen_width   = 20
        self.track_color = QColor("#2E3440")
        self.text_color  = QColor("#ECEFF4")


        self.setMinimumSize(250, 250)

        self.timer = QTimer(self)
        self.timer.setInterval(50)  # cada 50 ms
        self.timer.timeout.connect(self._tick)

    def sync_state(self):
        if self.clock.is_running and not self.timer.isActive():
            self.timer.start()
        elif not self.clock.is_running and self.timer.isActive():
            self.timer.stop()
        self.update()


    def paintEvent(self, event):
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

    def _tick(self):
        self.update()

    def format_time(self):
        min, sec    = divmod(self.clock.elapsed_time(), 60)
        hour, min   = divmod(min, 60)
        return '%02d:%02d:%02d' % (hour, min, sec)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(Path('stylesheet.qss').read_text())
    window = MainWindow(clock=Clock())
    window.show()
    sys.exit(app.exec())
