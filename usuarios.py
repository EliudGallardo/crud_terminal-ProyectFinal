from database import obtener_conexion

from logs import guardar_log

from validaciones import validar_texto
from validaciones import validar_entero
from validaciones import validar_correo


# =========================
# CREAR USUARIO
# =========================

def crear_usuario():

    nombre = input("Nombre: ")

    if not validar_texto(nombre):

        print("❌ Nombre inválido")

        return

    edad = input("Edad: ")

    if not validar_entero(edad):

        print("❌ Edad inválida")

        return

    correo = input("Correo: ")

    if not validar_correo(correo):

        print("❌ Correo inválido")

        return

    try:

        conexion = obtener_conexion()

        cursor = conexion.cursor()

        cursor.execute("""
        INSERT INTO usuarios(nombre, edad, correo)
        VALUES (?, ?, ?)
        """, (nombre, edad, correo))

        conexion.commit()

        conexion.close()

        guardar_log(f"Usuario agregado: {nombre}")

        print("✅ Usuario agregado correctamente")

    except Exception as e:

        print("❌ Error:", e)


# =========================
# MOSTRAR USUARIOS
# =========================

def mostrar_usuarios():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()

    print("\n======= USUARIOS =======\n")

    for usuario in usuarios:

        print(f"""
ID: {usuario[0]}
Nombre: {usuario[1]}
Edad: {usuario[2]}
Correo: {usuario[3]}
========================
""")

    conexion.close()

    guardar_log("Consulta de usuarios")


# =========================
# ACTUALIZAR USUARIO
# =========================

def actualizar_usuario():

    id_usuario = input("ID usuario: ")

    if not validar_entero(id_usuario):

        print("❌ ID inválido")

        return

    nombre = input("Nuevo nombre: ")

    if not validar_texto(nombre):

        print("❌ Nombre inválido")

        return

    edad = input("Nueva edad: ")

    if not validar_entero(edad):

        print("❌ Edad inválida")

        return

    correo = input("Nuevo correo: ")

    if not validar_correo(correo):

        print("❌ Correo inválido")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    UPDATE usuarios
    SET nombre = ?, edad = ?, correo = ?
    WHERE id = ?
    """, (nombre, edad, correo, id_usuario))

    conexion.commit()

    conexion.close()

    guardar_log(f"Usuario actualizado ID: {id_usuario}")

    print("✅ Usuario actualizado")


# =========================
# ELIMINAR USUARIO
# =========================

def eliminar_usuario():

    id_usuario = input("ID usuario: ")

    if not validar_entero(id_usuario):

        print("❌ ID inválido")

        return

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
    DELETE FROM usuarios
    WHERE id = ?
    """, (id_usuario,))

    conexion.commit()

    conexion.close()

    guardar_log(f"Usuario eliminado ID: {id_usuario}")

    print("✅ Usuario eliminado")