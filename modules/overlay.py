
from PySide6.QtWidgets import QWidget, QSizeGrip, QLabel, QVBoxLayout
from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QPainter, QColor, QPen


class Overlay(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.setGeometry(200, 200, 500, 220)

        self.drag_position = None

        self.label = QLabel("ÁREA DE LECTURA OCR")
        self.label.setStyleSheet(
            "color: #00ff88; font-weight: bold;"
        )

        self.grip = QSizeGrip(self)

        layout = QVBoxLayout(self)
        layout.addWidget(self.label)
        layout.addStretch()
        layout.addWidget(
            self.grip,
            alignment=Qt.AlignmentFlag.AlignRight |
                     Qt.AlignmentFlag.AlignBottom
        )

    def paintEvent(self, event):
        painter = QPainter(self)

        pen = QPen(QColor("#00ff88"), 3)
        painter.setPen(pen)

        painter.drawRect(
            self.rect().adjusted(2, 2, -2, -2)
        )

        painter.fillRect(
            self.rect(),
            QColor(0, 255, 136, 15)
        )

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self.drag_position is not None:
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

    def mouseReleaseEvent(self, event):
        self.drag_position = None




    def get_capture_region(self):

        screen = self.screen()
        screen_geometry = screen.geometry()

        position = self.mapToGlobal(
            self.rect().topLeft()
        )

        left = position.x() - screen_geometry.x()
        top = position.y() - screen_geometry.y()

        return {
            "left": left,
            "top": top,
            "width": self.width(),
            "height": self.height()
        }
