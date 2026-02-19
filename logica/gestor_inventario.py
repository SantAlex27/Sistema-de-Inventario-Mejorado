import os
from entidades.producto import Producto


class GestorInventario:
    def __init__(self, ruta_archivo="datos/inventario.txt"):
        self.ruta = ruta_archivo
        self.lista_productos = []
        self._asegurar_directorio()
        self.cargar_datos()

    def _asegurar_directorio(self):
        """Crea la carpeta 'datos' si no existe."""
        os.makedirs(os.path.dirname(self.ruta), exist_ok=True)

    def cargar_datos(self):
        try:
            # Si el archivo no existe, lo creamos (Requisito 3.2)
            if not os.path.exists(self.ruta):
                with open(self.ruta, 'w') as f:
                    pass
                return

            with open(self.ruta, 'r') as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue  # Salta líneas vacías

                    # Manejo de excepciones por si el archivo está corrupto
                    try:
                        c, n, s, p = linea.split('|')
                        self.lista_productos.append(Producto(c, n, int(s), float(p)))
                    except ValueError:
                        print(f" Saltando línea corrupta: {linea}")

        except PermissionError:
            print(" Error: No tienes permisos para acceder al archivo de datos.")

    def actualizar_producto(self, codigo, nueva_cantidad, nuevo_precio):
        """Busca un producto y actualiza sus valores."""
        encontrado = False
        for p in self.lista_productos:
            if p.codigo == codigo:
                p.stock = nueva_cantidad
                p.precio = nuevo_precio
                encontrado = True
                break

        if encontrado:
            self.guardar_datos()
            print(f" Registro {codigo} actualizado correctamente en el archivo.")
        else:
            print(f"Error: El código {codigo} no existe en el inventario.")

    def eliminar_producto(self, codigo):
        """Elimina un producto por su código."""
        cantidad_inicial = len(self.lista_productos)
        self.lista_productos = [p for p in self.lista_productos if p.codigo != codigo]

        if len(self.lista_productos) < cantidad_inicial:
            self.guardar_datos()
            print(f" Producto {codigo} eliminado exitosamente.")
        else:
            print(f" No se pudo eliminar: El código {codigo} no fue encontrado.")

    def guardar_datos(self):
        """Almacenamiento de Inventarios en Archivos."""
        try:
            with open(self.ruta, 'w') as f:
                for p in self.lista_productos:
                    f.write(p.formato_archivo() + "\n")
        except PermissionError:
            print(" Error: No se tienen permisos de escritura.")

    def registrar_producto(self, producto):
        self.lista_productos.append(producto)
        self.guardar_datos()
        print(f" Producto '{producto.nombre}' registrado con éxito.")

    def eliminar_producto(self, codigo):
        original_count = len(self.lista_productos)
        self.lista_productos = [p for p in self.lista_productos if p.codigo != codigo]

        if len(self.lista_productos) < original_count:
            self.guardar_datos()
            print(f" Producto con código {codigo} eliminado.")
        else:
            print(" No se encontró el producto.")