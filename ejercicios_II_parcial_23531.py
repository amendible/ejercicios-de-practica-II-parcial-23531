#II PARCIAL 2353
#Ejercicio listas enlazadas simples
class Nodo:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class Lista_enlazada:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def agregar_al_inicio(self, data):
        nuevo_nodo = Nodo(data)
        nuevo_nodo.next = self.head
        self.head = nuevo_nodo

    def agregar_al_final(self, data):
        if not self.head:
            self.head = Nodo(data=data)
            return
        temporal = self.head
        while temporal.next:
            temporal = temporal.next
        temporal.next = Nodo(data=data)

    def delete_node(self, key):
        actual = self.head
        previo = None
        while actual and actual.data != key:
            previo = actual
            actual = actual.next
        if actual is None:
            return
        if previo is None:
            self.head = actual.next
        else:
            previo.next = actual.next
            actual.next = None

    def get_last_node(self):
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        return temp.data

    def print_list(self):
        node = self.head
        while node is not None:
            print(node.data, end=" --> ")
            node = node.next
        print()

    def obtener_longitud(self):
        contador = 0
        actual = self.head
        while actual:
            contador += 1
            actual = actual.next
        return contador

    def insertar_en_posicion(self, data, pos):
        if pos == 0:
            self.agregar_al_inicio(data)
            return
        actual = self.head
        contador = 0
        while actual.next and contador < pos - 1:
            actual = actual.next
            contador += 1
        nuevo_nodo = Nodo(data)
        nuevo_nodo.next = actual.next
        actual.next = nuevo_nodo

    def Mover_dato(self, nombre, posiciones, direccion):
        if self.is_empty():
            print("La lista está vacía.")
            return

        # Buscar el jugador y registrar su posición actual
        actual = self.head
        pos_actual = 0
        encontrado = False
        while actual:
            if actual.data == nombre:
                encontrado = True
                break
            pos_actual += 1
            actual = actual.next

        if not encontrado:
            print(f"El jugador '{nombre}' no existe en la lista.")
            return

        longitud = self.obtener_longitud()

        if direccion == "adelante":
            nueva_pos = max(0, pos_actual - posiciones)
        elif direccion == "atras":
            nueva_pos = min(longitud - 1, pos_actual + posiciones)
        else:
            print("Dirección inválida. Use 'adelante' o 'atras'.")
            return

        if nueva_pos == pos_actual:
            print(f"'{nombre}' ya está en la posición destino. No se realizó ningún movimiento.")
            return

        self.delete_node(nombre)

        # Al eliminar el nodo, los índices siguientes se recorren -1
        if nueva_pos > pos_actual:
            nueva_pos -= 1

        self.insertar_en_posicion(nombre, nueva_pos)
        print(f"'{nombre}' movido {posiciones} posición(es) {direccion}. "
              f"Posición anterior: {pos_actual} --> Nueva posición: {nueva_pos}.")


#EJEMPLOS

lista_juego = Lista_enlazada()
lista_juego.agregar_al_final("Ana")
lista_juego.agregar_al_final("Juan")
lista_juego.agregar_al_final("Luis")
lista_juego.agregar_al_final("María")
lista_juego.agregar_al_final("Carlos")

print("Lista inicial:")
lista_juego.print_list()

print("\nCASO 1: Mover_dato('Juan', 1, 'adelante')")
lista_juego.Mover_dato("Juan", 1, "adelante")
lista_juego.print_list()

print("\nCASO 2: Mover_dato('Luis', 2, 'atras')")
lista_juego.Mover_dato("Luis", 2, "atras")
lista_juego.print_list()

print("\nCASO 3: Mover_dato('María', 10, 'adelante')  [sobrepasa la cabeza]")
lista_juego.Mover_dato("María", 10, "adelante")
lista_juego.print_list()

print("\nCASO 4: Mover_dato('Juan', 20, 'atras')  [sobrepasa el final]")
lista_juego.Mover_dato("Juan", 20, "atras")
lista_juego.print_list()

print("\nCASO 5: Mover_dato('Pedro', 2, 'adelante')  [jugador no existe]")
lista_juego.Mover_dato("Pedro", 2, "adelante")
lista_juego.print_list()

print("\nCASO 6: Lista vacía")
lista_vacia = Lista_enlazada()
lista_vacia.Mover_dato("Juan", 3, "adelante")

print("\nCASO 7: Mover_dato('Ana', 1, 'diagonal')  [dirección inválida]")
lista_juego.Mover_dato("Ana", 1, "diagonal")
lista_juego.print_list()

print("\nCASO 8: Mover_dato('María', 3, 'adelante')  [María ya está en pos 0]")
lista_juego.Mover_dato("María", 3, "adelante")
lista_juego.print_list()


#Ejercicio listas circulares
import random

class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None


class Lista_Circular(object):

    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def length(self):
        cur = self.head
        count = 0
        while cur is not None:
            count += 1
            if cur.next == self.head:
                break
            else:
                cur = cur.next
        return count

    def add_last(self, data):
        node = Node(data)
        if self.is_empty():
            self.head = node
            node.next = self.head
        else:
            cur = self.head
            while cur.next is not self.head:
                cur = cur.next
            cur.next = node
            node.next = self.head


def crear_tablero():
    tablero = Lista_Circular()
    casillas = [
        "Salida",
        "Avenida Mediterráneo",
        "Boulevard Báltico",
        "Plaza Oriental",
        "Calle Vermont",
        "Avenida Connecticut",
        "Parque Saint James",
        "Bulevar Pensilvania",
        "Avenida Virginia",
        "Jardines del Rey",
        "Paseo Boardwalk"
    ]
    for casilla in casillas:
        tablero.add_last(casilla)
    return tablero


def tirar_dado():
    return random.randint(1, 6)


def mostrar_propiedades(jugadores):
    print("\n" + "=" * 40)
    print("       RESULTADO FINAL")
    print("=" * 40)
    for nombre, info in jugadores.items():
        print(f"\n{nombre}:")
        if info["propiedades"]:
            for p in info["propiedades"]:
                print(f"   - {p}")
        else:
            print("   Sin propiedades.")
    print("=" * 40)


def jugar():
    tablero = crear_tablero()

    print("=" * 40)
    print("      MONOPOLIO SIMPLIFICADO")
    print("=" * 40)
    nombre1 = input("\nNombre del Jugador 1: ").strip() or "Jugador 1"
    nombre2 = input("Nombre del Jugador 2: ").strip() or "Jugador 2"

    jugadores = {
        nombre1: {"nodo": tablero.head, "vueltas": 0, "propiedades": []},
        nombre2: {"nodo": tablero.head, "vueltas": 0, "propiedades": []},
    }

    duenos = {}
    propiedades_disponibles = tablero.length() - 1

    while True:
        vueltas_max = max(j["vueltas"] for j in jugadores.values())
        if vueltas_max >= 3:
            print("\nUn jugador completo 3 vueltas. El juego termina.")
            break
        if propiedades_disponibles == 0:
            print("\nTodas las propiedades han sido compradas. El juego termina.")
            break

        print("\n" + "-" * 40)
        print("MENU")
        print("  1. Tirar dado")
        print("  2. Finalizar juego")
        opcion = input("Elige una opcion: ").strip()

        if opcion == "2":
            print("\nEl usuario decidio finalizar el juego.")
            break

        if opcion != "1":
            print("Opcion no valida, intenta de nuevo.")
            continue

        print(f"\nQuien lanza el dado?")
        print(f"  1. {nombre1}  (vueltas: {jugadores[nombre1]['vueltas']})")
        print(f"  2. {nombre2}  (vueltas: {jugadores[nombre2]['vueltas']})")
        eleccion = input("Elige (1 o 2): ").strip()

        if eleccion == "1":
            jugador_actual = nombre1
        elif eleccion == "2":
            jugador_actual = nombre2
        else:
            print("Opcion no valida, intenta de nuevo.")
            continue

        info = jugadores[jugador_actual]
        dado = tirar_dado()
        print(f"\n{jugador_actual} saco un {dado}.")

        nuevo_nodo = info["nodo"]

        for _ in range(dado):
            nuevo_nodo = nuevo_nodo.next
            if nuevo_nodo is tablero.head:
                info["vueltas"] += 1
                print(f"{jugador_actual} paso por SALIDA (vuelta #{info['vueltas']}).")
                if info["vueltas"] >= 3:
                    break

        info["nodo"] = nuevo_nodo
        casilla = nuevo_nodo.data
        print(f"{jugador_actual} cayo en: {casilla}")

        if casilla == "Salida":
            print(f"Estas en la Salida. Sigue adelante!")
        elif casilla in duenos:
            if duenos[casilla] == jugador_actual:
                print(f"Ya eres dueno de {casilla}.")
            else:
                print(f"{casilla} ya pertenece a {duenos[casilla]}.")
        else:
            duenos[casilla] = jugador_actual
            info["propiedades"].append(casilla)
            propiedades_disponibles -= 1
            print(f"{jugador_actual} adquirio {casilla}.")

    mostrar_propiedades(jugadores)


jugar()