from database import obtener_conexion

from logs import guardar_log


# =========================
# TRUNCAR TABLAS
# =========================

def truncar_tabla():

    print("""

======= TRUNCAR TABLAS =======

1. Usuarios
2. Productos
3. Ventas
4. Todas las tablas

==============================

""")

    opcion = input("Seleccione tabla: ")

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    try:

        # =========================
        # USUARIOS
        # =========================

        if opcion == "1":

            # Primero ventas
            cursor.execute("DELETE FROM ventas")

            # Luego usuarios
            cursor.execute("DELETE FROM usuarios")

            guardar_log("Tabla usuarios truncada")

            print("✅ Tabla usuarios vaciada")

        # =========================
        # PRODUCTOS
        # =========================

        elif opcion == "2":

            # Primero ventas
            cursor.execute("DELETE FROM ventas")

            # Luego productos
            cursor.execute("DELETE FROM productos")

            guardar_log("Tabla productos truncada")

            print("✅ Tabla productos vaciada")

        # =========================
        # VENTAS
        # =========================

        elif opcion == "3":

            cursor.execute("DELETE FROM ventas")

            guardar_log("Tabla ventas truncada")

            print("✅ Tabla ventas vaciada")

        # =========================
        # TODAS
        # =========================

        elif opcion == "4":

            cursor.execute("DELETE FROM ventas")

            cursor.execute("DELETE FROM productos")

            cursor.execute("DELETE FROM usuarios")

            guardar_log("Todas las tablas truncadas")

            print("✅ Todas las tablas vaciadas")

        else:

            print("❌ Opción inválida")

            conexion.close()

            return

        conexion.commit()

    except Exception as e:

        print("❌ Error:", e)

    finally:

        conexion.close()