import sys
from clock import Clock
from PySide6.QtCore import QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

clock = Clock()

class CircularCountdownWidget(QWidget):
    def __init__(self, total_seconds: int = 60, parent=None):
        super().__init__(parent)
        self.total_ms = max(1, total_seconds) * 1000
        self.remaining_ms = self.total_ms

        self.pen_width = 20
        self.track_color = QColor("#2E3440")
        self.progress_color = QColor("#5E81AC")
        self.text_color = QColor("#ECEFF4")

        # Tamaño mínimo recomendado para que no se aplaste
        self.setMinimumSize(200, 200)

        # Timer de alta frecuencia para animación suave
        self.timer = QTimer(self)
        self.timer.setInterval(50)  # cada 50 ms
        self.timer.timeout.connect(self._tick)

    def set_duration(self, seconds: int):
        self.timer.stop()
        self.total_ms = max(1, seconds) * 1000
        self.remaining_ms = self.total_ms
        self.update()

    def start(self):
        if self.remaining_ms <= 0:
            self.remaining_ms = self.total_ms
        self.timer.start()

    def pause(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.remaining_ms = self.total_ms
        self.update()

    def _tick(self):
        self.remaining_ms -= self.timer.interval()
        if self.remaining_ms <= 0:
            self.remaining_ms = 0
            self.timer.stop()
        # Solicita a Qt que vuelva a ejecutar paintEvent
        self.update()

    def _format_time(self) -> str:
        # Redondeo hacia arriba para mostrar el segundo actual mientras corre
        total_secs = (self.remaining_ms + 999) // 1000
        mins, secs = divmod(total_secs, 60)
        return f"{mins:02d}:{secs:02d}"

    def paintEvent(self, event):
        painter = QPainter(self)
        # Antialiasing para bordes circulares suaves y sin dientes de sierra
        painter.setRenderHint(QPainter.Antialiasing)

        # Calcular un cuadrado centrado dejando margen para el grosor del trazo
        side = min(self.width(), self.height()) - self.pen_width * 2
        if side <= 0:
            return

        x = (self.width() - side) / 2
        y = (self.height() - side) / 2
        rect = QRectF(x, y, side, side)

        # 1. Dibujar el círculo base (riel)
        track_pen = QPen(self.track_color, self.pen_width)
        track_pen.setCapStyle(Qt.RoundCap)
        painter.setPen(track_pen)
        painter.drawEllipse(rect)

        # 2. Dibujar el arco de progreso restante
        fraction = self.remaining_ms / self.total_ms
        # En Qt: 1 grado = 16 unidades. Sentido horario = ángulo negativo.
        start_angle = 90 * 16  # Arriba (12 en punto)
        span_angle = int(-360 * 16 * fraction)

        if span_angle != 0:
            progress_pen = QPen(self.progress_color, self.pen_width)
            progress_pen.setCapStyle(Qt.RoundCap)
            painter.setPen(progress_pen)
            painter.drawArc(rect, start_angle, span_angle)

        # 3. Dibujar el texto del tiempo en el centro
        font = QFont("Sans Serif", int(side * 0.18), QFont.Bold)
        painter.setFont(font)
        painter.setPen(self.text_color)
        painter.drawText(rect, Qt.AlignCenter, self._format_time())


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Countdown Circular - PySide6")
        self.setStyleSheet("background-color: #1B2028;")
        self.resize(320, 400)

        layout = QVBoxLayout(self)

        self.countdown = CircularCountdownWidget(total_seconds=30)
        layout.addWidget(self.countdown, alignment=Qt.AlignCenter)

        btn_layout = QHBoxLayout()
        btn_start = QPushButton("Iniciar")
        btn_pause = QPushButton("Pausar")
        btn_reset = QPushButton("Reiniciar")

        for b in (btn_start, btn_pause, btn_reset):
            b.setStyleSheet(
                "QPushButton { background-color: #3B4252; color: #ECEFF4; "
                "padding: 8px 14px; border-radius: 6px; font-weight: bold; }"
                "QPushButton:hover { background-color: #4C566A; }"
            )

        btn_start.clicked.connect(self.countdown.start)
        btn_pause.clicked.connect(self.countdown.pause)
        btn_reset.clicked.connect(self.countdown.reset)

        btn_layout.addWidget(btn_start)
        btn_layout.addWidget(btn_pause)
        btn_layout.addWidget(btn_reset)
        layout.addLayout(btn_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
