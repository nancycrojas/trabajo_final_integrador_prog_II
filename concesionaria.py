class Concesionaria:

    def __init__(self, numero_id, nombre):
        self.__numero_id = numero_id
        self.__nombre = nombre
        self.__clientes = []
        self.__sucursales = []
        self.__vehiculos = []

    def establecer_numero_id(self, numero_id):
        self.__numero_id = numero_id

    def establecer_nombre(self, nombre):
        self.__nombre = nombre

    def agregar_cliente(self, cliente):
        self.__clientes.append(cliente)

    def remover_cliente(self, cliente):
        self.__clientes.remove(cliente)

    def agregar_sucursal(self, sucursal):
        self.__sucursales.append(sucursal)

    def remover_sucursal(self, sucursal):
        self.__sucursales.remove(sucursal)

    def agregar_vehiculo(self, vehiculo):
        self.__vehiculos.append(vehiculo)

    def remover_vehiculo(self, vehiculo):
        self.__vehiculos.remove(vehiculo)

    def obtener_numero_id(self):
        return self.__numero_id

    def obtener_nombre(self):
        return self.__nombre

    def obtener_clientes(self):
        return self.__clientes

    def obtener_sucursales(self):
        return self.__sucursales

    def obtener_vehiculos(self):
        return self.__vehiculos
    
    # punto 5
    def __eq__(self, other):
        if not isinstance(other, Concesionaria):
            return False
        return self.__numero_id == other.__numero_id

    def __str__(self):
        if self.__clientes:
            clientes_txt = "\n    " + "\n    ".join(str(c) for c in self.__clientes)
        else:
            clientes_txt = "sin clientes"

        if self.__sucursales:
            sucursales_txt = "\n    " + "\n    ".join(str(s) for s in self.__sucursales)
        else:
            sucursales_txt = "sin sucursales"

        if self.__vehiculos:
            vehiculos_txt = "\n    " + "\n    ".join(str(v) for v in self.__vehiculos)
        else:
            vehiculos_txt = "sin vehiculos"

        return (
        "Concesionaria(\n"
        f"  id={self.__numero_id},\n"
        f"  nombre='{self.__nombre}',\n"
        f"  clientes=[{clientes_txt}],\n"
        f"  sucursales=[{sucursales_txt}],\n"
        f"  vehiculos=[{vehiculos_txt}]\n"
        ")"
    )

