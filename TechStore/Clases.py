class Producto():
    def __init__(self, nombre, precio_base, stock):
        self.nombre=nombre
        self.precio_base=precio_base
        self.stock=stock

    def aplicar_descuento(self, porcentaje):
        descuento=self.precio_base*(porcentaje/100)
        self.precio_base -= descuento
        print(f"Descuento aplicado: {descuento}%. Nuevo precio: ${self.precio_base}")

    def actualizar_stock(self, cantidad):
        if (self.stock + cantidad) < 0:
            print("No hay suficiente stock para realizar la venta")
        else: 
            self.stock += cantidad
            print(f"Stock actualizado: {self.stock}")

    class Categoria():
        def __init__(self, nombre_categoria, lista_productos):
            self.nombre=nombre_categoria
            self.lista_productos=lista_productos

        def agregar_producto(self, producto):
            self.lista_productos.append(producto)
            print(f"Producto {producto.nombre} agregado a la categoría {self.nombre}")

        def valor_total_categoria(self):
            suma=0
            for m in self.lista_productos:
                suma+=m.precio_base*m.stock
            print(f"Valor total de la categoria {self.nombre}: ${suma}")

class Pedido():
    def __init__(self, cliente):
        self.cliente=cliente
        self.lista_comprados=[]
        self.estados="Pendiente"

    def agregar_producto(self, product):
        self.lista_comprados.append(product)
        print(f"Agregaste el producto {product.nombre} al carrito")

    def calcular_total(self):
        total=0
        for x in self.lista_comprados:
            total+=x.precio
        print(f"El total de productos comprados es ${total}, el iva es ${0.16*total} y dando sumado ${1.16*total:0.2f}")

    def finalizar_pedido(self, listab):
        self.estado="Completado"
        for x in self.lista_comprados:
            for y in listab:
                if x.nombre==y.nombre:
                    y.stock-=1
                    print(f"El producto {y.nombre} se le quito un elemento")

