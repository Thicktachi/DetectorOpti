
import unicodedata
import re


def normalize_text(text):
    """Normaliza texto para facilitar las coincidencias."""

    text = text.lower()

    text = unicodedata.normalize("NFD", text)

    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Mn"
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def detect_word(text, target):
    """Comprueba si el texto contiene la palabra objetivo."""

    if not text or not target:
        return False

    normalized_text = normalize_text(text)
    normalized_target = normalize_text(target)

    return normalized_target in normalized_text
