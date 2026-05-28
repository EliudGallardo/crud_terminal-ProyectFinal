from database import obtener_conexion

from logs import guardar_log

from validaciones import validar_texto
from validaciones import validar_decimal
from validaciones import validar_entero


# =========================
# CREAR PRODUCTO
# =========================

def crear_producto():

    nombre = input("Nombre producto: ")

    if not validar_texto(nombre):

        print("❌ Nombre inválido")

        return

    precio = input("Precio: ")

    if not validar_decimal(precio):

        print("❌ Precio inválido")

        return

    stock = input("Stock: ")

    if not validar_entero(stock):

        print("❌ Stock inválido")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    INSERT INTO productos(nombre, precio, stock)
    VALUES (?, ?, ?)
    """, (nombre, precio, stock))

    conexion.commit()

    conexion.close()

    guardar_log(f"Producto agregado: {nombre}")

    print("✅ Producto agregado")


# =========================
# MOSTRAR PRODUCTOS
# =========================

def mostrar_productos():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")

    productos = cursor.fetchall()

    print("\n======= PRODUCTOS =======\n")

    for producto in productos:

        print(f"""
ID: {producto[0]}
Nombre: {producto[1]}
Precio: ${producto[2]}
Stock: {producto[3]}
==========================
""")

    conexion.close()

    guardar_log("Consulta de productos")


# =========================
# ACTUALIZAR PRODUCTO
# =========================

def actualizar_producto():

    id_producto = input("ID producto: ")

    if not validar_entero(id_producto):

        print("❌ ID inválido")

        return

    nombre = input("Nuevo nombre: ")

    if not validar_texto(nombre):

        print("❌ Nombre inválido")

        return

    precio = input("Nuevo precio: ")

    if not validar_decimal(precio):

        print("❌ Precio inválido")

        return

    stock = input("Nuevo stock: ")

    if not validar_entero(stock):

        print("❌ Stock inválido")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    UPDATE productos
    SET nombre = ?, precio = ?, stock = ?
    WHERE id = ?
    """, (nombre, precio, stock, id_producto))

    conexion.commit()

    conexion.close()

    guardar_log(f"Producto actualizado ID: {id_producto}")

    print("✅ Producto actualizado")


# =========================
# ELIMINAR PRODUCTO
# =========================

def eliminar_producto():

    id_producto = input("ID producto: ")

    if not validar_entero(id_producto):

        print("❌ ID inválido")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    DELETE FROM productos
    WHERE id = ?
    """, (id_producto,))

    conexion.commit()

    conexion.close()

    guardar_log(f"Producto eliminado ID: {id_producto}")

    print("✅ Producto eliminado")