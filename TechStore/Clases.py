class Producto():
    def __init__(self, nombre, precio_base, stock):
        self.nombre=nombre
        self.precio_base=precio_base
        self.stock=stock

    def aplicar_descuento(self, porcentaje):
        descuento = self.precio_base*(porcentaje/100)