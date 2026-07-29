from views.menu import mostrar_menu
from views.productos import (
    agregar_producto,
    mostrar_producto,
    buscar_producto, actualizar_producto, eliminar_producto)

while True:
    mostrar_menu()
    opcion = input("Ingrese un numero: ")
    if opcion =="1":
        agregar_producto()
    elif opcion =="2":
        mostrar_producto()
    elif opcion =="3":
        buscar_producto()
    elif opcion =="4":
        actualizar_producto()
    elif opcion =="5":
        eliminar_producto()
    elif opcion =="6":
        print("Saliendo del sistema")
        break

    else:
        print("Opcion no valida")