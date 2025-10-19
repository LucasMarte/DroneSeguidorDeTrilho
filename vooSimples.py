#https://github.com/damiafuentes/DJITelloPy

from djitellopy import Tello
import time

def voo_simples():
    # Cria uma instância do drone Tello
    tello = Tello()

    # Conecta ao drone
    tello.connect()

    # Imprime o nível de bateria
    print(f"Nível de bateria: {tello.get_battery()}%")

    # Decola o drone
    tello.takeoff()

    # Aguarda 5 segundos no ar
    time.sleep(5)

    # Pousa o drone
    tello.land()

    # Desconecta do drone
    tello.end()