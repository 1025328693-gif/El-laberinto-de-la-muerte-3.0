import time
import random

rooms = {
    'Comienzo': {'habitaciones': ['1'], 'items': []},
    '1': {'habitaciones': ['Comienzo', '2'], 'items': []},
    '2': {'habitaciones': ['1','4','3'], 'items': []},
    '3': {'habitaciones': ['2','4'], 'items': ['trampa']},
    '4': {'habitaciones': ['2','5','6'], 'items': []},
    '5': {'habitaciones': ['4'], 'items': ['llave']},
    '6': {'habitaciones': ['4','7'], 'items': []},
    '7': {'habitaciones': ['6','8','10'], 'items': []},
    '8': {'habitaciones': ['7','9'], 'items': ['monstruo']},
    '9': {'habitaciones': ['8'], 'items': []},
    '10': {'habitaciones': ['7','11'], 'items': []},
    '11': {'habitaciones': ['10','12'], 'items': []},
    '12': {'habitaciones': ['11','Salida'], 'items': ['jefe']},
    'Salida': {'habitaciones': [], 'items': []},
}

room = 'Comienzo'
inventory = []
vida = 3
movimientos = 0
jefe_derrotado = False

print("🏰 Bienvenido al Laberinto")
print("Encuentra la llave.")
print("Sobrevive.")
print("Escapa.")
time.sleep(2)

while True:
    print("\n============================")
    print("📍 Estás en la habitación:", room)
    print("❤️ Vida:", vida)
    print("🎒 Inventario:", inventory)
    print("📊 Movimientos:", movimientos)

    if vida <= 0:
        print("💀 Has perdido...")
        break

    for i in rooms[room]['habitaciones']:
        print("➡ Puedes ir a", i)

    new_room = input("¿Qué habitación eliges? ")

    if new_room not in rooms[room]['habitaciones']:
        print("❌ Esa habitación no existe")
        continue

    if new_room == 'Salida':
        if 'llave' not in inventory:
            print("🚪 Necesitas la llave primero.")
            continue
        if not jefe_derrotado:
            print("🔥 El jefe final bloquea tu escape.")
            continue
        print("🏆 ¡GANASTE! Escapaste del Laberinto.")
        break

    room = new_room
    movimientos += 1

    # EVENTOS

    if 'llave' in rooms[room]['items']:
        print("🔑 Encontraste una llave")
        inventory.append('llave')
        rooms[room]['items'].remove('llave')

    if 'trampa' in rooms[room]['items']:
        print("🪤 ¡Caíste en una trampa! Pierdes 1 vida.")
        vida -= 1
        rooms[room]['items'].remove('trampa')

    if 'monstruo' in rooms[room]['items']:
        print("👾 ¡Un monstruo aparece!")
        pelea = random.choice([True, False])
        if pelea:
            print("⚔️ Lo derrotaste.")
        else:
            print("💥 Te hirió. Pierdes 1 vida.")
            vida -= 1
        rooms[room]['items'].remove('monstruo')

    if 'jefe' in rooms[room]['items'] and not jefe_derrotado:
        print("🔥 ¡EL JEFE FINAL APARECE!")
        print("⚔️ La batalla comienza...")
        time.sleep(1)
        resultado = random.choice([True, False])
        if resultado:
            print("🏆 Derrotaste al jefe final.")
            jefe_derrotado = True
        else:
            print("💀 El jefe te golpea fuerte. Pierdes 2 vidas.")
            vida -= 2

    time.sleep(1)
