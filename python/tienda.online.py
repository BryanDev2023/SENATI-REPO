
"""
================================================================================================================================
                                        TIENDA ONLINE - BRYAN QUINTANA & JUSTIN CALDERÓN                                             
================================================================================================================================
Ejercicio para el entregable del curso de Algoritmia para el Desarrollo de Programas.
En este ejercicio, se implementará una tienda online con un sistema de productos, usuarios y ventas.
El usuario inicia sesión para que pueda realizar compras, ver productos y ver las ventas realizadas.
================================================================================================================================
                                                            GRACIAS :)
================================================================================================================================
"""

# BASE DE DATOS
productos = {
    "camiseta": (10.99, 25),
    "pantalon": (29.99, 15),
    "zapatos": (49.99, 10),
    "chaqueta": (79.99, 5),
    "polera": (19.99, 20),
    "jacket": (59.99, 8),
    "lentes": (14.99, 30),
    "shorts": (24.99, 12),
}

usuarios = [
    { "id": 1, "nombre": "Juan Pérez", "email": "juan.perez@example.com", "direccion": "Calle 123" },
    { "id": 2, "nombre": "María López", "email": "maria.lopez@example.com", "direccion": "Avenida 456" },
    { "id": 3, "nombre": "Carlos García", "email": "carlos.garcia@example.com", "direccion": "Boulevard 789" },
    { "id": 4, "nombre": "Ana Martínez", "email": "ana.martinez@example.com", "direccion": "Calle 321" },
]

ventas_realizadas = []

# Mostrar todos los productos disponibles con su precio y stock
def mostrar_productos():
    print("""
    ======================
    PRODUCTOS DISPONIBLES
    ======================
    """)

    # Recorrer el diccionario de productos y mostrar el nombre del producto, su precio y stock
    for producto, (precio, stock) in productos.items():
        print(f"{producto.capitalize()}: S/. {precio} - Stock: {stock}")

# Mostrar todas las ventas realizadas con el nombre del usuario, producto comprado, cantidad y total de la venta
def mostrar_ventas():
    print("""
    ======================
    VENTAS REALIZADAS
    ======================
    """)

    # Recorrer la lista de ventas_realizadas y mostrar el nombre del usuario, producto comprado, cantidad y total de la venta
    for venta in ventas_realizadas:
        print(f"{venta['usuario']} compró {venta['cantidad']} {venta['producto']}(s) por S/. {venta['total']:.2f}")

# Función para iniciar sesión con el email del usuario
def login(email):
    for usuario in usuarios:
        if usuario["email"] == email:
            return usuario
    return None

# Función para realizar una venta, actualizando el stock del producto y registrando la venta realizada
def realizar_venta(usuario, producto, cantidad):
    # Verificar si el producto existe y si hay suficiente stock
    if producto not in productos:
        print("Producto no encontrado.")
        return
    
    # Obtener el precio y stock del producto
    precio, stock = productos[producto]

    # Verificar si hay suficiente stock para la cantidad solicitada
    # El stock es la cantidad disponible en tienda, y la cantidad es lo que el usuario desea comprar
    if cantidad > stock:
        print("Stock insuficiente.")
        return
    
    # Calcular el total (total = precio * cantidad)
    # Actualizar el stock del producto (stock_actualizado = stock - cantidad)
    total = precio * cantidad
    productos[producto] = (precio, stock - cantidad)

    # Crear la venta
    venta = {
        "usuario": usuario["nombre"],
        "producto": producto,
        "cantidad": cantidad,
        "total": total
    }

    # Agregar la venta realizada a la lista de ventas_realizadas
    ventas_realizadas.append(venta)
    print(f"Venta realizada: {usuario['nombre']} compró {cantidad} {producto}(s) por S/. {total:.2f}")

# Función principal para ejecutar la tienda online (lÓGICA DE LA TIENDA)
def main():
    print("""
    =============================
    BIENVENIDO A LA TIENDA ONLINE
    =============================
    """)

    mostrar_productos()

    # Solicitar al usuario su email para iniciar sesión
    email = str(input("\nIngrese su email para iniciar sesión: "))
    usuario = login(email)

    # Usando un bucle while para permitir al usuario hacer multiples ventas
    while True:
        # Si el usuario existe, empieza toda la lógica
        if usuario:
            print(f"Bienvenido, {usuario['nombre']}!")
        
            # Solicitar al usuario el nombre del producto que desea comprar y la cantidad
            producto = str(input("Ingrese el nombre del producto que desea comprar: ")).lower()
            cantidad = int(input("Ingrese la cantidad que desea comprar: "))
        
            realizar_venta(usuario, producto, cantidad)
            mostrar_ventas()

            # Preguntar al usuario si desea realizar otra compra, si no, salir del programa
            seguir = str(input("¿Desea realizar otra compra? (s/n): ")).lower()
            if seguir != 's':
                print("Gracias por visitar nuestra tienda online. ¡Hasta luego!")
                break
        else:
            # Si el usuario no existe, mostrar un mensaje de error y salir del programa
            # Break es una palabra clave para poder finalizar un bucle
            print("Usuario no encontrado. Por favor, intente nuevamente.")
            break

# Ejecutar la función principal para iniciar la tienda online
main()
