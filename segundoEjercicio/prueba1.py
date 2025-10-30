from tipos import Nombre, Nif, Fecha
from persona import Persona
from jugador import Jugador


def main() -> None:
	nombre = Nombre("Ana Pérez")
	nif = Nif("12345678A")
	fecha = Fecha(2000, 5, 17)
	persona = Persona(nombre, nif, fecha)
	jugador = Jugador(persona, 42)

	print("--- Persona ---")
	print(persona)
	print("Diccionario:", persona.to_dict())
	print()
	print("--- Jugador ---")
	print(jugador)
	print("Diccionario:", jugador.to_dict())


if __name__ == "__main__":
	main()