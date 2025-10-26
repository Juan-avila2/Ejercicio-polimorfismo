
from Gato import Gato
from Pez import Pez
from Pinguino import Pinguino
from Serpiente import Serpiente
from Observador import Observador
from firebase_config import registrar_accion


animales = [
    Gato("Gato", 2),
    Pez("Pez", 1),
    Pinguino("Pingüino", 3),
    Serpiente("Serpiente", 4)
]


obs = Observador()
for animal in animales:
    animal.agregar_observador(obs)


while True:
    print("\n--- Menú de Animales ---")
    for i, a in enumerate(animales):
        print(f"{i+1}. {a.especie}")
    print("5. Salir")

    opcion = input("Elige un animal: ")
    if opcion == "5":
        break

    try:
        animal = animales[int(opcion)-1]
    except:
        print("Opción inválida.")
        continue

    print(f"\nHas elegido: {animal.especie}")
    print("1. Pedir comida")
    print("2. Asustarse")
    print("3. Hablar")
    print("4. Cambiar estado de ánimo")

    accion = input("Selecciona acción: ")

    if accion == "1":
        animal.pedir_comida()
        registrar_accion(animal.especie, "pedir_comida")
    elif accion == "2":
        animal.asustarse()
        registrar_accion(animal.especie, "asustarse")
    elif accion == "3":
        animal.hablar()
        registrar_accion(animal.especie, "hablar")
    elif accion == "4":
        nuevo = input("Nuevo estado de ánimo: ")
        animal.estado_animo = nuevo
        registrar_accion(animal.especie, f"cambiar_estado → {nuevo}")
    else:
        print("Acción inválida.")
