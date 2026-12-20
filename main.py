
import sys
import cv2

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

from PySide6.QtCore import QTimer, Qt

from modules.overlay import Overlay
from modules.screen_capture import capture_region
from modules.text_reader import read_text
from PySide6.QtWidgets import QLineEdit
from modules.signal_detector import detect_word
import subprocess

app = QApplication(sys.argv)

# Variables principales
is_reading = False
sound_triggered = False

# Recuadro flotante
window = Overlay()
window.show()

# Panel de control
control = QWidget()
control.setWindowTitle("ScreenText Detector")
control.setWindowFlags(
    control.windowFlags() |
    Qt.WindowType.WindowStaysOnTopHint
)

control.setFixedSize(350, 300)

layout = QVBoxLayout(control)

status = QLabel("Detector detenido")

start_button = QPushButton("INICIAR LECTURA")
stop_button = QPushButton("DETENER")

text_output = QTextEdit()
text_output.setReadOnly(True)
text_output.setPlaceholderText(
    "El texto detectado aparecerá aquí..."
)

target_input = QLineEdit()
target_input.setPlaceholderText("Palabra o frase a detectar")

match_status = QLabel("Esperando coincidencia...")

layout.addWidget(QLabel("PALABRA OBJETIVO:"))
layout.addWidget(target_input)
layout.addWidget(match_status)

layout.addWidget(status)
layout.addWidget(start_button)
layout.addWidget(stop_button)
layout.addWidget(QLabel("TEXTO DETECTADO:"))
layout.addWidget(text_output)


# Función de lectura
def capture_loop():

    global is_reading

    if not is_reading:
        return

    try:
        # Obtener región seleccionada
        region = window.get_capture_region()
        screen = window.screen()

        # Ocultar ventanas para capturar Chrome
        window.hide()
        control.hide()

        def process_capture():

            global is_reading
            global sound_triggered 

            try:
                # Capturar región
                screenshot = capture_region(screen, region)

                # Guardar imagen temporal
                success = screenshot.save("capture.png")

                if not success:
                    raise RuntimeError("Error guardando captura")

                # Procesar imagen
                image = cv2.imread("capture.png")

                if image is None:
                    raise RuntimeError("Error leyendo imagen")

                # Reconocimiento OCR
                detected_text = read_text(image)

                if detected_text:
                    text_output.setPlainText(detected_text)
                    status.setText("Lectura activa")

                    target = target_input.text()

                    if target and detect_word(detected_text, target):
                        match_status.setText("¡COINCIDENCIA DETECTADA!")
                        match_status.setStyleSheet(
                            "color: #00cc66; font-weight: bold;"
                        )

                      # Emitir sonido solamente una vez
                        if not sound_triggered:
                            subprocess.Popen([
                            "afplay",
                            "/System/Library/Sounds/Glass.aiff"
                        ])

                        sound_triggered = True
                        print("¡ALERTA SONORA!", target)

                    else:
                        match_status.setText("Sin coincidencias")
                        match_status.setStyleSheet("color: gray;")

                        # Rearmar detector
                        sound_triggered = False
 
                else:
                    text_output.setPlainText("No se detectó texto.")

                    match_status.setText("Sin coincidencias")
                    match_status.setStyleSheet("color: gray;")

                    sound_triggered = False

            except Exception as error:
                print("Error:", error)
                status.setText("Error durante la lectura")

            finally:
                window.show()
                control.show()

                # Repetir lectura cada 500 ms
                if is_reading:
                    QTimer.singleShot(10000, capture_loop)

        QTimer.singleShot(200, process_capture)

    except Exception as error:
        print("Error:", error)
        status.setText("Error de captura")


# Iniciar lectura
def start_reading():

    global is_reading

    if not is_reading:
        is_reading = True
        status.setText("Iniciando lectura...")
        capture_loop()


# Detener lectura
def stop_reading():

    global is_reading

    is_reading = False
    status.setText("Detector detenido")


start_button.clicked.connect(start_reading)
stop_button.clicked.connect(stop_reading)

control.show()

sys.exit(app.exec())
