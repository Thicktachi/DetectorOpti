
def capture_region(screen, region):
    """
    Captura exactamente la región seleccionada.
    Las coordenadas son relativas a la pantalla
    y están expresadas en píxeles lógicos de Qt.
    """

    screenshot = screen.grabWindow(
        0,
        region["left"],
        region["top"],
        region["width"],
        region["height"]
    )

    if screenshot.isNull():
        raise RuntimeError("No se pudo capturar la pantalla")

    return screenshot
