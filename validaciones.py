import re


# =========================
# VALIDAR TEXTO
# =========================

def validar_texto(texto):

    if texto.strip() == "":

        return False

    return True


# =========================
# VALIDAR ENTERO POSITIVO
# =========================

def validar_entero(numero):

    try:

        valor = int(numero)

        if valor < 0:

            return False

        return True

    except:

        return False


# =========================
# VALIDAR DECIMAL
# =========================

def validar_decimal(numero):

    try:

        valor = float(numero)

        if valor < 0:

            return False

        return True

    except:

        return False


# =========================
# VALIDAR CORREO
# =========================

def validar_correo(correo):

    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if re.match(patron, correo):

        return True

    return False