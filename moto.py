# punto 3

import vehiculo


class Moto(vehiculo.Vehiculo):

    def __init__(
        self, numero_id, marca, modelo, anio, sucursal_id, estado_id, cilindrada
    ):
        super().__init__(numero_id, marca, modelo, anio, sucursal_id, estado_id)
        self.__cilindrada = cilindrada

    def establecer_cilindrada(self, cilindrada):
        self.__cilindrada = cilindrada

    def obtener_cilindrada(self):
        return self.__cilindrada
    
    def __str__(self):
        return (
            f"Moto(id={self.obtener_numero_id()}, "
            f"marca='{self.obtener_marca()}', modelo='{self.obtener_modelo()}', "
            f"anio={self.obtener_anio()}, sucursal_id={self.obtener_sucursal_id()}, "
            f"estado_id={self.obtener_estado_id()}, cilindrada={self.__cilindrada})"
        )
