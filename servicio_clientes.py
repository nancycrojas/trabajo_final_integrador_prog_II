# punto 6

from servicio_concesionarias import ServicioConcesionarias


class ServicioClientes:

    def obtener_total_ventas_por_cliente(self, concesionaria_id, cliente_id):
        
        servicio = ServicioConcesionarias()
        concesionaria = servicio.obtener_por_id(concesionaria_id)

        if concesionaria is None:
            return 0

        clientes = getattr(concesionaria, "obtener_clientes", lambda: [])()
        existe_cliente = False
        for c in clientes:
            if hasattr(c, "obtener_numero_id"):
                cid = c.obtener_numero_id()
            else:
                cid = c.get("numero_id") if isinstance(c, dict) else None

            try:
                if cid is not None and int(cid) == int(cliente_id):
                    existe_cliente = True
                    break
            except (TypeError, ValueError):
                pass

        if not existe_cliente:
            return 0

        total = 0
        sucursales = getattr(concesionaria, "obtener_sucursales", lambda: [])()
        for s in sucursales:
            ventas = getattr(s, "obtener_ventas", lambda: [])()
            for v in ventas:
                if hasattr(v, "obtener_cliente_id"):
                    v_cliente_id = v.obtener_cliente_id()
                    v_monto = v.obtener_monto()
                elif isinstance(v, dict):
                    v_cliente_id = v.get("cliente_id")
                    v_monto = v.get("monto", 0)
                else:
                    continue

                try:
                    if int(v_cliente_id) == int(cliente_id):
                        total += int(v_monto)
                except (TypeError, ValueError):
                    continue

        return total
