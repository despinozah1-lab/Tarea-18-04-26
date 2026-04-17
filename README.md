# Árbol AVL en Python

Este proyecto implementa un Árbol AVL (Adelson-Velsky y Landis) en Python, extendiendo la funcionalidad de un Árbol Binario de Búsqueda (ABB) mediante balanceo automático a través de rotaciones.

El sistema incluye una interfaz interactiva en línea de comandos (CLI) que permite al usuario gestionar el árbol de manera eficiente.

---

## Funcionalidades

* Inserción de elementos con mantenimiento automático del balance
* Búsqueda de elementos dentro del árbol
* Eliminación de nodos con reequilibrio
* Carga de datos desde un archivo CSV
* Visualización del árbol mediante Graphviz
* Interfaz de línea de comandos (CLI)

---

## Descripción

Un Árbol AVL es una estructura de datos que garantiza que la diferencia de altura entre los subárboles izquierdo y derecho de cualquier nodo no sea mayor a uno. Esta propiedad permite mantener un rendimiento óptimo en operaciones fundamentales.

Complejidad de operaciones:

* Inserción: O(log n)
* Búsqueda: O(log n)
* Eliminación: O(log n)

---

## Requisitos

* Python 3.x
* Biblioteca `graphviz`

Instalación de dependencias:

```bash
pip install graphviz
```

Instalación de Graphviz en el sistema:

* Windows: https://graphviz.org/download/
* Linux: sudo apt-get install graphviz
* macOS: brew install graphviz

---

## Ejecución

Para ejecutar el programa:

```bash
py -3 avl.py
```

O alternativamente:

```bash
python avl.py
```

---

## Uso

El programa presenta un menú interactivo con las siguientes opciones:

1. Insertar un número
2. Buscar un número
3. Eliminar un número
4. Cargar desde archivo CSV
5. Visualizar árbol con Graphviz
6. Salir

---

## Formato de archivo CSV

El sistema admite archivos CSV con valores enteros separados por comas o por líneas.

Ejemplo en una sola línea:

```csv
50,30,70,20,40,60,80
```

Ejemplo en múltiples líneas:

```csv
50
30
70
20
40
60
80
```

---

## Visualización

El programa genera una representación gráfica del árbol en formato PNG utilizando Graphviz, lo que permite analizar visualmente su estructura y balance.

---

## Estructura del proyecto

```
arbol-avl-python/
│
├── avl.py
├── datos.csv
├── README.md
```

---

## Tecnologías utilizadas

* Python
* Graphviz

---

## Consideraciones

* No se permiten valores duplicados en el árbol.
* El balance se mantiene automáticamente mediante rotaciones:

  * Izquierda-Izquierda (LL)
  * Derecha-Derecha (RR)
  * Izquierda-Derecha (LR)
  * Derecha-Izquierda (RL)

---

## Autor

Proyecto desarrollado con fines académicos como práctica de estructuras de datos.

---

## Licencia

Este proyecto es de uso libre para fines educativos y puede ser modificado según sea necesario.
