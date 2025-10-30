from datetime import date


class Nombre:
    def __init__(self, texto: str):
        if not isinstance(texto, str) or not texto.strip():
            raise ValueError("Nombre debe ser una cadena no vacía")
        self.texto = texto.strip()

    def __str__(self) -> str:
        return self.texto


class Nif:
    def __init__(self, nif: str):
        if not isinstance(nif, str) or not nif.strip():
            raise ValueError("NIF debe ser una cadena no vacía")
        self.value = nif.strip()

    def __str__(self) -> str:
        return self.value


class Fecha:
    def __init__(self, year: int, month: int, day: int):
        try:
            self.value = date(year, month, day)
        except Exception as e:
            raise ValueError(f"Fecha inválida: {e}")

    def __str__(self) -> str:
        return self.value.isoformat()