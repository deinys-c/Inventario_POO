class Producto:
    def __init__(self,nombre,cantidad,precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def valor_total(self):
        return self.cantidad * self.precio
    
def buscar_producto(inventario, nombre):
    for nuevo_producto in inventario:
        if nuevo_producto.nombre.lower() == nombre.lower():
            return nuevo_producto
    return None
inventario = []
print("    Inventario    ")

while True:
    print("1. Añadir Producto")
    print("2. Vender Producto")
    print("3. Buscar Producto")
    print("4. Ver Inventario")
    print("5. Salir")
    opcion = int(input("< "))
    if not 0 < opcion < 6:
        print("Opcion no Válida")
        continue
    if opcion == 5:
        print("Gracias por usar")
        break
    elif opcion == 1:
        nombre = input("Nombre: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        nuevo_producto = Producto(nombre, cantidad, precio)
        inventario.append(nuevo_producto)
        print(f"Producto añadido. Valor total: {nuevo_producto.valor_total()}")
    elif opcion == 2:
        if len(inventario) == 0:
            print("No hay Stock")
        else:
            nombre = input("Nombre del Producto: ")
            producto_encontrado = buscar_producto(inventario, nombre)
            if producto_encontrado is not None:
                venta = int(input("Cantidad a Vender: "))
                if venta <= producto_encontrado.cantidad:
                    producto_encontrado.cantidad -= venta   
                else:
                    print("Cantidad Insufiente")
                if producto_encontrado.cantidad == 0:
                    inventario.remove(producto_encontrado)
                    print("Producto Agotado y Eliminado")
                elif producto_encontrado.cantidad > 0:
                    print(f"Vendido. Quedan {producto_encontrado.cantidad} {producto_encontrado.nombre}")
            else:
                print("Producto no encontrado")
    elif opcion == 3:
        if len(inventario) == 0:
            print("No hay Stock")
        else:
            nombre = input("Nombre del Producto: ")
            producto_encontrado = buscar_producto(inventario, nombre)
            if producto_encontrado is not None:
                print(f"{producto_encontrado.nombre} - {producto_encontrado.cantidad} uds - {producto_encontrado.precio} $/ud - Total: {producto_encontrado.valor_total()}")
            else:
                print("Producto no Encontrado")
    elif opcion == 4:
        if len(inventario) == 0:
            print("No hay Stock")
        for i,nuevo_producto in enumerate(inventario, 1):
            print(f"{i}. {nuevo_producto.nombre} - {nuevo_producto.cantidad} uds - {nuevo_producto.precio}€/ud - Total: {nuevo_producto.valor_total()}")