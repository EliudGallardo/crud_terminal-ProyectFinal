from database import crear_tablas

from usuarios import crear_usuario
from usuarios import mostrar_usuarios
from usuarios import actualizar_usuario
from usuarios import eliminar_usuario

from productos import crear_producto
from productos import mostrar_productos
from productos import actualizar_producto
from productos import eliminar_producto

from ventas import registrar_venta
from ventas import mostrar_ventas

from truncar import truncar_tabla

from backup import respaldar_tablas
from backup import restaurar_tablas

from logs import mostrar_historial

crear_tablas()


while True:

    print("""

============ MENU ============

===== USUARIOS =====

1. Crear usuario
2. Mostrar usuarios
3. Actualizar usuario
4. Eliminar usuario

===== PRODUCTOS =====

5. Crear producto
6. Mostrar productos
7. Actualizar producto
8. Eliminar producto

===== VENTAS =====

9. Registrar venta
10. Mostrar ventas

===== SISTEMA =====

11. Truncar tablas
12. Generar respaldo JSON
13. Restaurar respaldo JSON
14. Ver historial

15. Salir

==============================

""")

    opcion = input("Seleccione una opción: ")

    # =========================
    # USUARIOS
    # =========================

    if opcion == "1":

        crear_usuario()

    elif opcion == "2":

        mostrar_usuarios()

    elif opcion == "3":

        actualizar_usuario()

    elif opcion == "4":

        eliminar_usuario()

    # =========================
    # PRODUCTOS
    # =========================

    elif opcion == "5":

        crear_producto()

    elif opcion == "6":

        mostrar_productos()

    elif opcion == "7":

        actualizar_producto()

    elif opcion == "8":

        eliminar_producto()

    # =========================
    # VENTAS
    # =========================

    elif opcion == "9":

        registrar_venta()

    elif opcion == "10":

        mostrar_ventas()

    # =========================
    # SISTEMA
    # =========================

    elif opcion == "11":

        truncar_tabla()

    elif opcion == "12":

        respaldar_tablas()

    elif opcion == "13":

        restaurar_tablas()

    elif opcion == "14":

        mostrar_historial()

    elif opcion == "15":

        print("👋 Saliendo del sistema...")

        break

    else:

        print("❌ Opción inválida")