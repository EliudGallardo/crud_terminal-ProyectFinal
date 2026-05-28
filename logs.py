from datetime import datetime

ARCHIVO_LOG = "historial.log"


# =========================
# GUARDAR LOG
# =========================

def guardar_log(mensaje):

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(ARCHIVO_LOG, "a", encoding="utf-8") as archivo:

        archivo.write(f"[{fecha}] {mensaje}\n")


# =========================
# MOSTRAR HISTORIAL
# =========================

def mostrar_historial():

    try:

        with open(ARCHIVO_LOG, "r", encoding="utf-8") as archivo:

            contenido = archivo.read()

            print("\n========== HISTORIAL ==========\n")

            print(contenido)

    except FileNotFoundError:

        print("❌ No existe historial todavía")