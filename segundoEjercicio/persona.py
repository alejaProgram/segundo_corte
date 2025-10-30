from typing import Any
from tipos import Nombre, Nif, Fecha


class Persona:
    def __init__(self, nombre: Nombre, nif: Nif, fechaNac: Fecha):
        if not isinstance(nombre, Nombre):
            raise TypeError("nombre debe ser una instancia de Nombre")
        if not isinstance(nif, Nif):
            raise TypeError("nif debe ser una instancia de Nif")
        if not isinstance(fechaNac, Fecha):
            raise TypeError("fechaNac debe ser una instancia de Fecha")

        self.nombre = nombre
        self.nif = nif
        self.fechaNac = fechaNac

    def __str__(self) -> str:
        return f"Persona(nombre={self.nombre}, nif={self.nif}, fechaNac={self.fechaNac})"

    def to_dict(self) -> dict:
        return {
            "nombre": str(self.nombre),
            "nif": str(self.nif),
            "fechaNac": str(self.fechaNac),
        }