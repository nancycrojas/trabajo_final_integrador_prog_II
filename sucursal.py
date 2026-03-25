# punto 1

class Sucursal:
    def __init__(self, numero_id, direccion):
        self.__numero_id = numero_id
        self.__direccion = direccion
        self.__ventas = [] 

    def establecer_numero_id(self, numero_id):
        self.__numero_id = numero_id

    def establecer_direccion(self, direccion):
        self.__direccion = direccion

    def agregar_venta(self, venta):
        """Agrega una venta (objeto Venta) a la sucursal."""
        self.__ventas.append(venta)

    def remover_venta(self, venta):
        """Remueve una venta existente."""
        self.__ventas.remove(venta)

    def obtener_numero_id(self):
        return self.__numero_id

    def obtener_direccion(self):
        return self.__direccion

    def obtener_ventas(self):
        """Devuelve la lista de ventas de la sucursal."""
        return self.__ventas
    
    # punto 5
    def __eq__(self, other):
        if not isinstance(other, Sucursal):
            return False
        return self.__numero_id == other.__numero_id

    def __str__(self):
        if self.__ventas:
            ventas_txt = "\n      " + "\n      ".join(str(v) for v in self.__ventas)
        else:
            ventas_txt = "sin ventas"
        return (
        "Sucursal(\n"
        f"  id={self.__numero_id},\n"
        f"  direccion='{self.__direccion}',\n"
        f"  ventas={ventas_txt}\n"
        ")"
    )


    

