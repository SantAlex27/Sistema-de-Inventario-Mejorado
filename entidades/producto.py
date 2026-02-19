class Producto:
    def __init__(self, codigo, nombre, stock, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.stock = stock
        self.precio = precio

    def formato_archivo(self):
        """Devuelve una línea lista para escribir en el TXT."""
        return f"{self.codigo}|{self.nombre}|{self.stock}|{self.precio}"

    def __str__(self):
        return f"[{self.codigo}] {self.nombre.ljust(15)} | Stock: {self.stock} | Precio: ${self.precio:.2f}"