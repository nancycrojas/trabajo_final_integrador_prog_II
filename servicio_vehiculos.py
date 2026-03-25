# punto 7

from servicio_concesionarias import ServicioConcesionarias


class ServicioVehiculos:

    def obtener_vehiculos_por_sucursal_y_estado(self, concesionaria_id, sucursal_id, estado_id):
        
        servicio = ServicioConcesionarias()
        concesionaria = servicio.obtener_por_id(concesionaria_id)
        if concesionaria is None:
            return []

        try:
            sucursal_id = int(sucursal_id)
            estado_id = int(estado_id)
        except (TypeError, ValueError):
            return []

        sucursal = next(
            (s for s in concesionaria.obtener_sucursales()
             if int(s.obtener_numero_id()) == sucursal_id),
            None
        )
        if sucursal is None:
            return []

        vehiculos_filtrados = []
        for v in concesionaria.obtener_vehiculos():
            try:
                v_sucursal = int(v.obtener_sucursal_id())
                v_estado = int(v.obtener_estado_id())
            except (TypeError, ValueError):
                continue

            if v_sucursal == sucursal_id and v_estado == estado_id:
                vehiculos_filtrados.append(v)

        return vehiculos_filtrados
