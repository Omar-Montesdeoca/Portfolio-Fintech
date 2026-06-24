# 🚀 Sistema de Gestión de Cartera de Inversiones (FinTech CLI v2)

¡Bienvenido a **FinTech CLI v2**! Esta es una aplicación interactiva por consola desarrollada en Python que simula el panel de control de un usuario dentro de una plataforma de inversión moderna (como Trade Republic o DeGiro). El programa permite gestionar de forma dinámica un listado de activos financieros como acciones o criptomonedas.


## 📋 Requisitos del Proyecto

La aplicación ha sido desarrollada siguiendo estrictamente los siguientes criterios técnicos y de negocio:

* **Estructura de Datos Dinámica:** La cartera (`portfolio`) se gestiona mediante una lista de diccionarios, donde cada uno representa un activo con las claves: `ticker`, `name`, `price` y `quantity`.
* **Inicialización:** El sistema arranca con activos precargados (Apple, Google, Tesla, Amazon y Microsoft) para evitar que la interfaz comience vacía.
* **Menú Interactivo Continuo:** Un bucle continuo (`while True`) mantiene la terminal activa ofreciendo opciones estructuradas al usuario.
* **Validación y Robustez (Try/Except):** El sistema exige datos numéricos válidos y positivos para el precio y la cantidad. Si el usuario introduce texto de forma errónea, el programa captura el error mediante bloques `try/except` sin romperse.
* **Limpieza de Datos:** Todos los tíkers y nombres se limpian de espacios en blanco (`.strip()`) y se transforman automáticamente a mayúsculas (`.upper()`).


## 🛠️ Funcionalidades del Menú

El panel de control cuenta con 4 opciones principales de fácil acceso:

1.  **`a.` Ver cartera actual:** Recorre y muestra de manera limpia y ordenada todos los activos invertidos, formateando los precios a dos decimales con la divisa en Euros (€). Si la cartera se vacía, notifica al usuario.
2.  **`b.` Añadir/Comprar activos:** Permite registrar un nuevo activo financiero asegurando la correcta validación de sus tipos de datos.
3.  **`c.` Calcular valor total:** Multiplica la cantidad por el precio de compra de cada activo en la lista y calcula el capital total acumulado invertido.
4.  **`d.` Salir:** Cierra la aplicación de manera segura despidiendo al usuario.


## 💻 Requisitos Técnicos

* **Lenguaje:** Python 3.x
* **Librerías:** Ninguna (Usa únicamente módulos nativos del lenguaje).


## 🚀 Cómo Ejecutar el Proyecto

1. Asegúrate de tener instalado Python en tu equipo.
2. Guarda el código del script en un archivo llamado `portfolio_management.py`.
3. Abre tu terminal o consola de comandos en la carpeta donde guardaste el archivo.
4. Ejecuta el siguiente comando:
```bash
python portfolio_management.py