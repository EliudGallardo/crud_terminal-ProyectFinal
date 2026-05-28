import sqlite3

# =========================
# CONEXION BD
# =========================

DATABASE = "tienda.db"


def obtener_conexion():

    conexion = sqlite3.connect(DATABASE)

    conexion.execute("PRAGMA foreign_keys = ON")

    return conexion


# =========================
# CREAR TABLAS
# =========================

def crear_tablas():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    # =========================
    # TABLA USUARIOS
    # =========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER NOT NULL,
        correo TEXT UNIQUE NOT NULL
    )
    """)

    # =========================
    # TABLA PRODUCTOS
    # =========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER NOT NULL
    )
    """)

    # =========================
    # TABLA VENTAS
    # =========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER,
        producto_id INTEGER,
        cantidad INTEGER NOT NULL,

        FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id),

        FOREIGN KEY(producto_id)
        REFERENCES productos(id)
    )
    """)

    conexion.commit()

    conexion.close()