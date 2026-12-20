
import pytesseract
import cv2


def read_text(image):

    # Convertir a escala de grises
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Mejorar contraste
    processed = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    # Reconocimiento de texto
    text = pytesseract.image_to_string(
        processed,
        lang="spa+eng",
        config="--psm 6"
    )

    return text.strip()
