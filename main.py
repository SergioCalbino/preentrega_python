from inventario.Inventario import Inventario


def main():

    inventario = Inventario()


    print("Ingrese una opcion: ")
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")

    opcion = ""

    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Ingrese una opción (1-5): ")

        if opcion == "1":
            # Validar nombre
            while True:
                nombre = input("Nombre: ").strip()
                if not nombre:
                    print("❌ El nombre no puede estar vacío. Intente de nuevo.")
                else:
                    break

            # Validar categoría
            while True:
                categoria = input("Categoría: ").strip()
                if not categoria:
                    print("La categoría no puede estar vacía. Intente de nuevo.")
                else:
                    break

            # Validar precio
            while True:
                try:
                    # Usamos int() y no float()
                    precio = int(input("Precio (sin centavos): "))
                    if precio <= 0:
                        print("El precio debe ser un entero positivo. Intente de nuevo.")
                    else:
                        break
                except ValueError:
                    print("❌ Error: El precio debe ser un número entero. Intente de nuevo.")

            inventario.agregar_producto(nombre, categoria, precio)

        elif opcion == "2":
            inventario.mostrar_productos()

        elif opcion == "3":
            producto_buscar = input("Ingrese el nombre del producto a buscar: ").strip()
            inventario.buscar_producto(producto_buscar)


        elif opcion == "4":
            inventario.mostrar_productos()

            while True:
                try:
                    posicion = int(input("Ingrese el NÚMERO (posición) del producto a eliminar: "))
                    inventario.eliminar_producto(posicion)
                    break

                except ValueError:
                    print("❌ Error: Debe ingresar un número entero para la posición.")

                except:
                    break

        elif opcion == "5":
            print("Saliendo del programa...")
            break











if __name__ == '__main__':
    main()