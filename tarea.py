import csv
from graphviz import Digraph


# -----------------------------
# Clase Nodo
# -----------------------------
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None
        self.altura = 1


# -----------------------------
# Clase AVL
# -----------------------------
class AVL:
    def __init__(self):
        self.raiz = None

    # Obtener altura
    def altura(self, nodo):
        return nodo.altura if nodo else 0

    # Calcular factor de balance
    def balance(self, nodo):
        return self.altura(nodo.izquierdo) - self.altura(nodo.derecho) if nodo else 0

    # Rotación derecha
    def rotar_derecha(self, y):
        x = y.izquierdo
        T2 = x.derecho

        x.derecho = y
        y.izquierdo = T2

        y.altura = 1 + max(self.altura(y.izquierdo), self.altura(y.derecho))
        x.altura = 1 + max(self.altura(x.izquierdo), self.altura(x.derecho))

        return x

    # Rotación izquierda
    def rotar_izquierda(self, x):
        y = x.derecho
        T2 = y.izquierdo

        y.izquierdo = x
        x.derecho = T2

        x.altura = 1 + max(self.altura(x.izquierdo), self.altura(x.derecho))
        y.altura = 1 + max(self.altura(y.izquierdo), self.altura(y.derecho))

        return y

    # Insertar un valor
    def insertar(self, nodo, valor):
        if not nodo:
            return Nodo(valor)
        elif valor < nodo.valor:
            nodo.izquierdo = self.insertar(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self.insertar(nodo.derecho, valor)
        else:
            return nodo  # No se permiten duplicados

        nodo.altura = 1 + max(self.altura(nodo.izquierdo), self.altura(nodo.derecho))

        balance = self.balance(nodo)

        # Casos de rotación
        # LL
        if balance > 1 and valor < nodo.izquierdo.valor:
            return self.rotar_derecha(nodo)

        # RR
        if balance < -1 and valor > nodo.derecho.valor:
            return self.rotar_izquierda(nodo)

        # LR
        if balance > 1 and valor > nodo.izquierdo.valor:
            nodo.izquierdo = self.rotar_izquierda(nodo.izquierdo)
            return self.rotar_derecha(nodo)

        # RL
        if balance < -1 and valor < nodo.derecho.valor:
            nodo.derecho = self.rotar_derecha(nodo.derecho)
            return self.rotar_izquierda(nodo)

        return nodo

    # Buscar un valor
    def buscar(self, nodo, valor):
        if not nodo:
            return False
        if valor == nodo.valor:
            return True
        elif valor < nodo.valor:
            return self.buscar(nodo.izquierdo, valor)
        else:
            return self.buscar(nodo.derecho, valor)

    # Obtener el nodo con valor mínimo
    def minimo(self, nodo):
        actual = nodo
        while actual.izquierdo:
            actual = actual.izquierdo
        return actual

    # Eliminar un valor
    def eliminar(self, nodo, valor):
        if not nodo:
            return nodo

        if valor < nodo.valor:
            nodo.izquierdo = self.eliminar(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self.eliminar(nodo.derecho, valor)
        else:
            # Nodo con un hijo o sin hijos
            if not nodo.izquierdo:
                return nodo.derecho
            elif not nodo.derecho:
                return nodo.izquierdo

            # Nodo con dos hijos
            temp = self.minimo(nodo.derecho)
            nodo.valor = temp.valor
            nodo.derecho = self.eliminar(nodo.derecho, temp.valor)

        if not nodo:
            return nodo

        nodo.altura = 1 + max(self.altura(nodo.izquierdo), self.altura(nodo.derecho))

        balance = self.balance(nodo)

        # Rebalanceo
        # LL
        if balance > 1 and self.balance(nodo.izquierdo) >= 0:
            return self.rotar_derecha(nodo)

        # LR
        if balance > 1 and self.balance(nodo.izquierdo) < 0:
            nodo.izquierdo = self.rotar_izquierda(nodo.izquierdo)
            return self.rotar_derecha(nodo)

        # RR
        if balance < -1 and self.balance(nodo.derecho) <= 0:
            return self.rotar_izquierda(nodo)

        # RL
        if balance < -1 and self.balance(nodo.derecho) > 0:
            nodo.derecho = self.rotar_derecha(nodo.derecho)
            return self.rotar_izquierda(nodo)

        return nodo

    # Cargar datos desde CSV
    def cargar_desde_csv(self, ruta):
        try:
            with open(ruta, newline="") as archivo:
                lector = csv.reader(archivo)
                for fila in lector:
                    for valor in fila:
                        self.raiz = self.insertar(self.raiz, int(valor))
            print("Datos cargados exitosamente.")
        except Exception as e:
            print(f"Error al cargar el archivo: {e}")

    # Generar representación en Graphviz
    def graficar(self, nombre_archivo="arbol_avl"):
        dot = Digraph()
        self._agregar_nodos(dot, self.raiz)
        dot.render(nombre_archivo, format="png", view=True)
        print("Árbol generado como imagen PNG.")

    def _agregar_nodos(self, dot, nodo):
        if nodo:
            dot.node(str(nodo.valor))
            if nodo.izquierdo:
                dot.edge(str(nodo.valor), str(nodo.izquierdo.valor))
                self._agregar_nodos(dot, nodo.izquierdo)
            if nodo.derecho:
                dot.edge(str(nodo.valor), str(nodo.derecho.valor))
                self._agregar_nodos(dot, nodo.derecho)


# -----------------------------
# Interfaz de Línea de Comandos
# -----------------------------
def menu():
    arbol = AVL()

    while True:
        print("\n--- MENÚ ÁRBOL AVL ---")
        print("1. Insertar un número")
        print("2. Buscar un número")
        print("3. Eliminar un número")
        print("4. Cargar desde archivo CSV")
        print("5. Visualizar árbol con Graphviz")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                valor = int(input("Ingrese el número a insertar: "))
                arbol.raiz = arbol.insertar(arbol.raiz, valor)
                print("Número insertado correctamente.")
            except ValueError:
                print("Entrada inválida.")

        elif opcion == "2":
            try:
                valor = int(input("Ingrese el número a buscar: "))
                encontrado = arbol.buscar(arbol.raiz, valor)
                print(
                    "Elemento encontrado." if encontrado else "Elemento no encontrado."
                )
            except ValueError:
                print("Entrada inválida.")

        elif opcion == "3":
            try:
                valor = int(input("Ingrese el número a eliminar: "))
                arbol.raiz = arbol.eliminar(arbol.raiz, valor)
                print("Elemento eliminado (si existía).")
            except ValueError:
                print("Entrada inválida.")

        elif opcion == "4":
            ruta = input("Ingrese la ruta del archivo CSV: ")
            arbol.cargar_desde_csv(ruta)

        elif opcion == "5":
            arbol.graficar()

        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")


# -----------------------------
# Punto de entrada
# -----------------------------
if __name__ == "__main__":
    menu()
