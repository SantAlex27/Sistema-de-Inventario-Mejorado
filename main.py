from entidades.producto import Producto
from logica.gestor_inventario import GestorInventario


def menu_principal():
    # Instanciamos el gestor. Al hacerlo, se cargan los datos automáticamente desde el archivo.
    gestor = GestorInventario()

    while True:
        print("\n" + "=" * 50)
        print("   SISTEMA DE GESTIÓN DE INVENTARIO ")
        print("=" * 50)
        print("1. Agregar Nuevo Producto")
        print("2. Mostrar Inventario Completo")
        print("3. Actualizar Stock y Precio")
        print("4. Eliminar Producto")
        print("0. Salir del Sistema")
        print("=" * 50)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- Registro de Producto ---")
            try:
                cod = input("Código ID: ")
                nom = input("Nombre: ")
                stk = int(input("Cantidad en Stock: "))
                pre = float(input("Precio Unitario: "))

                nuevo_p = Producto(cod, nom, stk, pre)
                gestor.registrar_producto(nuevo_p)  # Guarda automáticamente en el archivo
            except ValueError:
                print(" Error: Stock y Precio deben ser valores numéricos.")

        elif opcion == "2":
            print("\n--- Inventario Actual ---")
            if not gestor.lista_productos:
                print("El inventario está vacío.")
            else:
                for p in gestor.lista_productos:
                    print(p)

        elif opcion == "3":
            print("\n--- Actualización de Datos ---")
            try:
                cod = input("Ingrese el Código del producto a editar: ")
                stk = int(input("Nueva Cantidad: "))
                pre = float(input("Nuevo Precio: "))
                # Llamamos al método de lógica que actualiza la lista y el TXT
                gestor.actualizar_producto(cod, stk, pre)
            except ValueError:
                print(" Error: Datos inválidos. Use números para cantidad y precio.")

        elif opcion == "4":
            print("\n--- Eliminar Producto ---")
            cod = input("Ingrese el Código del producto a borrar: ")
            gestor.eliminar_producto(cod)

        elif opcion == "0":
            print(" Cambios guardados. Cerrando sesión...")
            break

        else:
            print(" Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_principal()