#https://github.com/damiafuentes/DJITelloPy

from djitellopy import tello
import time

def conferirbateria():
    # Cria uma instância do drone Tello
    me = tello.Tello()

    # Conecta ao drone
    me.connect()

    # Imprime o nível de bateria
    print(f"Nível de bateria: {me.get_battery()}%")

conferirbateria()