from pathlib import Path
import sqlite3
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "ramada.db"
def agregar_producto():

    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()
    nombre= input("Nombre: ")

    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
    except ValueError:
        print("Error: El precio debe ser decimal y el stock debe ser un numero entero.")
        conexion.close()
        return

    cursor.execute("""
    INSERT INTO productos(nombre, precio, stock)
    VALUES (?, ?, ?)
    """, (nombre, precio, stock))

    conexion.commit()
    conexion.close()

    print("Producto registrado correctamente")


def mostrar_producto():
    conexion=sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conexion.close()
    if not productos:
        print("No hay productos registrados.")
        return
    print ("===PRODUCTOS===")
    for producto in productos:
        print(f"ID: {producto[0]}")
        print(f"Nombre: {producto[1]}")
        print(f"Precio: {producto[2]}")
        print(f"Stock: {producto[3]}")
        print ("-"*30)

def buscar_producto():
        nombre = input("Nombre del producto: ")
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute("""
        SELECT * FROM productos
            WHERE nombre = ?
                """, (nombre,))
        producto = cursor.fetchone()
        conexion.close()
        if producto:
            print ("Producto encontrado: ")
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Precio: {producto[2]}")
            print(f"Stock: {producto[3]}")
        else:
            print("producto no encontrado")


def actualizar_producto():
    nombre = input("Ingrese el nombre del producto a actualizar: ")
    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()
    cursor.execute("""
    SELECT * FROM productos WHERE nombre = ? """, (nombre,))
    producto = cursor.fetchone()
    if producto:
        precio = float(input("Nuevo precio: "))
        stock = int(input("Nuevo stock: "))
        cursor.execute("""
        UPDATE productos
        SET precio = ?, stock = ?
            WHERE nombre = ? """, (precio, stock, nombre))
        conexion.commit()
        print("producto actualizado correctamente")
    else:
        print("producto no encontrado")
        conexion.close()
def eliminar_producto():
    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()
    nombre = input("Ingrese el nombre del producto a eliminar: ")
    # Verificamos que exista
    cursor.execute("""
    SELECT * FROM productos
        WHERE nombre = ? """, (nombre,))

    producto = cursor.fetchone()
    if producto:

        cursor.execute("""
    DELETE FROM productos
            WHERE nombre = ? """, (nombre,))
        conexion.commit()
        print ("producto eliminado correctamente")
    else:
        print("producto no encontrado")

    conexion.close()

        
