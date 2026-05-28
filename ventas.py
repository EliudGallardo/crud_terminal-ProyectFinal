from database import obtener_conexion

from logs import guardar_log

from validaciones import validar_entero


# =========================
# REGISTRAR VENTA
# =========================

def registrar_venta():

    usuario_id = input("ID usuario: ")

    if not validar_entero(usuario_id):

        print("❌ ID usuario inválido")

        return

    producto_id = input("ID producto: ")

    if not validar_entero(producto_id):

        print("❌ ID producto inválido")

        return

    cantidad = input("Cantidad: ")

    if not validar_entero(cantidad):

        print("❌ Cantidad inválida")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    # =========================
    # VERIFICAR USUARIO
    # =========================

    cursor.execute("""
    SELECT * FROM usuarios
    WHERE id = ?
    """, (usuario_id,))

    usuario = cursor.fetchone()

    if not usuario:

        print("❌ Usuario no existe")

        conexion.close()

        return

    # =========================
    # VERIFICAR PRODUCTO
    # =========================

    cursor.execute("""
    SELECT * FROM productos
    WHERE id = ?
    """, (producto_id,))

    producto = cursor.fetchone()

    if not producto:

        print("❌ Producto no existe")

        conexion.close()

        return

    stock_actual = producto[3]

    # =========================
    # VALIDAR STOCK
    # =========================

    if int(cantidad) > stock_actual:

        print("❌ Stock insuficiente")

        conexion.close()

        return

    # =========================
    # REGISTRAR VENTA
    # =========================

    cursor.execute("""
    INSERT INTO ventas(usuario_id, producto_id, cantidad)
    VALUES (?, ?, ?)
    """, (usuario_id, producto_id, cantidad))

    # =========================
    # ACTUALIZAR STOCK
    # =========================

    nuevo_stock = stock_actual - int(cantidad)

    cursor.execute("""
    UPDATE productos
    SET stock = ?
    WHERE id = ?
    """, (nuevo_stock, producto_id))

    conexion.commit()

    conexion.close()

    guardar_log(
        f"Venta registrada Usuario:{usuario_id} Producto:{producto_id}"
    )

    print("✅ Venta registrada")


# =========================
# MOSTRAR VENTAS
# =========================

def mostrar_ventas():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    SELECT ventas.id,
           usuarios.nombre,
           productos.nombre,
           ventas.cantidad

    FROM ventas

    INNER JOIN usuarios
    ON ventas.usuario_id = usuarios.id

    INNER JOIN productos
    ON ventas.producto_id = productos.id
    """)

    ventas = cursor.fetchall()

    print("\n========= VENTAS =========\n")

    for venta in ventas:

        print(f"""
ID Venta: {venta[0]}
Usuario: {venta[1]}
Producto: {venta[2]}
Cantidad: {venta[3]}
===========================
""")

    conexion.close()

    guardar_log("Consulta de ventas")