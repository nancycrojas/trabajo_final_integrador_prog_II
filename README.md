# TFI - Programación II

Este proyecto corresponde al Trabajo Final Integrador de la materia Programación II de la Tecnicatura Universitaria en Desarrollo Web de la UNER.

## Requisitos

- Python 3 instalado
- pip

## Instalación

Abrí una terminal en la carpeta del proyecto y ejecutá:

```bash
pip install flask
```

## Ejecución

Una vez instalada la dependencia, levantá el servidor con:

```bash
python -m flask run
```

Si el servidor inicia correctamente, vas a ver un mensaje similar a este:

- Running on http://127.0.0.1:5000

Verificación en el navegador

Con el servidor levantado, abrí estas URLs en el navegador:

1. Ver concesionaria
   http://localhost:5000/concesionarias/1/
2. Ver total de ventas de un cliente
   http://localhost:5000/concesionarias/1/clientes/2/total-ventas/
3. Ver vehículos por sucursal y estado
   http://localhost:5000/concesionarias/1/sucursales/2/vehiculos?estado_id=1
