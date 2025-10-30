from persona import Persona


class Jugador:
    def __init__(self, persona: Persona, numFed: int):
        if not isinstance(persona, Persona):
            raise TypeError("persona debe ser una instancia de Persona")
        if not isinstance(numFed, int):
            raise TypeError("numFed debe ser un entero")
        if numFed < 0:
            raise ValueError("numFed debe ser un entero no negativo")

        self.persona = persona
        self.numFed = numFed

    def __str__(self) -> str:
        return f"Jugador(persona={self.persona.nombre}, numFed={self.numFed})"

    def to_dict(self) -> dict:
        return {
            "persona": self.persona.to_dict(),
            "numFed": self.numFed,
        }