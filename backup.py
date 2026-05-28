import json

from database import obtener_conexion

from logs import guardar_log


# =========================
# RESPALDAR TABLA
# =========================

def respaldar_tablas():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    tablas = ["usuarios", "productos", "ventas"]

    for tabla in tablas:

        cursor.execute(f"SELECT * FROM {tabla}")

        registros = cursor.fetchall()

        datos = []

        # =========================
        # USUARIOS
        # =========================

        if tabla == "usuarios":

            for registro in registros:

                datos.append({
                    "id": registro[0],
                    "nombre": registro[1],
                    "edad": registro[2],
                    "correo": registro[3]
                })

        # =========================
        # PRODUCTOS
        # =========================

        elif tabla == "productos":

            for registro in registros:

                datos.append({
                    "id": registro[0],
                    "nombre": registro[1],
                    "precio": registro[2],
                    "stock": registro[3]
                })

        # =========================
        # VENTAS
        # =========================

        elif tabla == "ventas":

            for registro in registros:

                datos.append({
                    "id": registro[0],
                    "usuario_id": registro[1],
                    "producto_id": registro[2],
                    "cantidad": registro[3]
                })

        # =========================
        # GUARDAR JSON
        # =========================

        with open(
            f"respaldos/{tabla}.json",
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    conexion.close()

    guardar_log("Respaldo JSON generado")

    print("✅ Respaldo generado correctamente")
    
    
    
    
    
    # =========================
# RESTAURAR TABLAS
# =========================

def restaurar_tablas():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    try:

        # =========================
        # LIMPIAR TABLAS
        # =========================

        cursor.execute("DELETE FROM ventas")

        cursor.execute("DELETE FROM productos")

        cursor.execute("DELETE FROM usuarios")

        # =========================
        # RESTAURAR USUARIOS
        # =========================

        with open(
            "respaldos/usuarios.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            usuarios = json.load(archivo)

            for usuario in usuarios:

                cursor.execute("""
                INSERT INTO usuarios
                (id, nombre, edad, correo)
                VALUES (?, ?, ?, ?)
                """, (
                    usuario["id"],
                    usuario["nombre"],
                    usuario["edad"],
                    usuario["correo"]
                ))

        # =========================
        # RESTAURAR PRODUCTOS
        # =========================

        with open(
            "respaldos/productos.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            productos = json.load(archivo)

            for producto in productos:

                cursor.execute("""
                INSERT INTO productos
                (id, nombre, precio, stock)
                VALUES (?, ?, ?, ?)
                """, (
                    producto["id"],
                    producto["nombre"],
                    producto["precio"],
                    producto["stock"]
                ))

        # =========================
        # RESTAURAR VENTAS
        # =========================

        with open(
            "respaldos/ventas.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            ventas = json.load(archivo)

            for venta in ventas:

                cursor.execute("""
                INSERT INTO ventas
                (id, usuario_id, producto_id, cantidad)
                VALUES (?, ?, ?, ?)
                """, (
                    venta["id"],
                    venta["usuario_id"],
                    venta["producto_id"],
                    venta["cantidad"]
                ))

        conexion.commit()

        guardar_log("Base de datos restaurada desde JSON")

        print("✅ Base de datos restaurada")

    except Exception as e:

        print("❌ Error:", e)

    finally:

        conexion.close()