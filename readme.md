# Sistema de Gestión de Inventario Mejorado V2

Este proyecto es un sistema de gestión de inventarios desarrollado en **Python** aplicando Programación Orientada a Objetos (POO) y persistencia de datos mediante archivos planos.

##  Nuevas Funcionalidades
- **Persistencia de Datos**: Los productos se almacenan en `Datos/inventario.txt`.
- **Carga Automática**: Al iniciar, el sistema reconstruye el inventario desde el archivo.
- **Manejo de Excepciones**: Control de errores para archivos no encontrados (`FileNotFoundError`), permisos (`PermissionError`) y datos inválidos (`ValueError`).
- **Arquitectura Modular**: Organización por paquetes (`Entidades`, `Logica`, `Datos`).

##  Estructura del Proyecto
- `main.py`: Punto de entrada y menú del sistema.
- `Entidades/`: Contiene la clase `Producto`.
- `Logica/`: Contiene el `GestorInventario` con la lógica de negocio.
- `Datos/`: Directorio donde reside el archivo de texto.

##  Cómo ejecutar
1. Clona el repositorio.
2. Asegúrate de tener Python 3.x instalado.
3. Ejecuta el archivo principal:
   ```bash
   python main.py