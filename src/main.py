from Clases import Guerrero, Mago
import time

#Mensaje para franco: si te pinta hacemos una función de pausa que se ejecute tras cada paso, lo considero muy rapido a todo el proceso.

def leer_int(mensaje, minimo=None, maximo=None):
    """Lee un entero validando límites."""
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"Debe ser >= {minimo}")
                continue
            if maximo is not None and valor > maximo:
                print(f"Debe ser <= {maximo}")
                continue
            return valor
        except ValueError:
            print("⚠️ Debes ingresar un número entero.")

def crear_personaje():
    print("\nPor favor elige la clase de tu Personaje: \n (0) Guerrero.\n (1) Mago")
    clase = leer_int("> ", 0, 1)

    nombre = input("Nombre: ").strip()
    fuerza = leer_int("Fuerza: ", 1)
    inteligencia = leer_int("Inteligencia: ", 1)
    defensa = leer_int("Defensa: ", 0)
    vida = leer_int("Vida: ", 1)

    if clase == 0:
        espada = leer_int("Espada (daño base): ", 1)
        return Guerrero(nombre, fuerza, inteligencia, defensa, vida, espada)
    else:
        libro = leer_int("Libro (poder base): ", 1)
        return Mago(nombre, fuerza, inteligencia, defensa, vida, libro)

def combate(jugador_1, jugador_2):
    turno = 1
    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print(f"\n--- Turno {turno} ---")
        print(f">>> Acción de {jugador_1.nombre}:")
        jugador_1.atacar(jugador_2)
        time.sleep(1.5)  # espera 1.5 segundos

        if jugador_2.esta_vivo():
            print(f">>> Acción de {jugador_2.nombre}:")
            jugador_2.atacar(jugador_1)
            time.sleep(1.5)  # espera 1.5 segundos

        turno += 1

    if jugador_1.esta_vivo():
        print(f"\n🏆 Ha ganado {jugador_1.nombre}")
    elif jugador_2.esta_vivo():
        print(f"\n🏆 Ha ganado {jugador_2.nombre}")
    else:
        print("\n🤝 Empate")

def Jugar():
    while True:
        opcion = leer_int(
            "Hola jugador/es, Bienvenido/s/a/as a 'El juego sin nombre'\n"
            "Indica qué quieres hacer:\n (0) Jugar.\n (1) Salir\n> ", 0, 1
        )

        if opcion == 1:
            print("Gracias por jugar. ¡Hasta pronto!")
            break

        print("\n=== Creación de Personajes ===")
        personaje_1 = crear_personaje()
        personaje_2 = crear_personaje()

        print("\n=== Comienza el combate ===")
        combate(personaje_1, personaje_2)
        print("\nEl juego ha terminado.\n")

if __name__ == "__main__":
    Jugar()
