import sys
from clock import Clock
from PySide6.QtCore import Qt, QSize, Slot, QTimer
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, 
                               QHBoxLayout, QVBoxLayout, QPushButton, 
                               QWidget, QLineEdit)

clock = Clock()
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        height = 650
        width  = 500

        # Settings for the window #
        self.setWindowTitle("Pomodoro Timer")
        self.setFixedSize(QSize(width, height))

        mainLayout = QVBoxLayout()
        hLayout    = QHBoxLayout() 

        ## Define buttons ##
        self.StartButton = QPushButton("Start timer")
        self.StartButton.clicked.connect(clock.start) 

        self.PauseButton = QPushButton("Pause timer")
        self.PauseButton.clicked.connect(clock.pause) 

        self.StopButton = QPushButton("Stop timer")
        self.StopButton.clicked.connect(self.save_info) 

        self.line = QLineEdit()
        self.line.setPlaceholderText("study, algebra... ")

        # Set Label for time display ##
        self.timeLabel = QLabel()
        self.timeLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.timeLabel.setStyleSheet(
            """
            font-weight: bold; 
            font-size:   24px; 
            width:       25px; 
            height:      25px;
            """)

        mainLayout.addWidget(self.timeLabel)
        mainLayout.addWidget(self.line)

        mainLayout.addLayout(hLayout)

        hLayout.addWidget(self.StartButton)
        hLayout.addWidget(self.PauseButton)
        hLayout.addWidget(self.StopButton)

        widget = QWidget()
        widget.setLayout(mainLayout)

        self.setCentralWidget(widget)

    @staticmethod
    def format_time():
        min, sec    = divmod(clock.show_time(), 60)
        hour, min   = divmod(min, 60)
        return '%02d:%02d:%02d' % (hour, min, sec)

    def displayTime(self):
        self.timeLabel.setText(self.format_time())

    @Slot()
    def save_info(self):
        label = self.line.text()
        clock.save_data(label, 0, 1, clock.stop())

    @Slot()
    def Buttons(self):
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()

    qtimer = QTimer()
    qtimer.timeout.connect(window.displayTime)
    qtimer.start(1000)

    window.show()
    sys.exit(app.exec())
