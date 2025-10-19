#https://github.com/damiafuentes/DJITelloPy
#video do indiano: https://www.youtube.com/watch?v=LmEcyQnfpDA&t=1137s

from djitellopy import tello
import time

def voo_simples():
    # Cria uma instância do drone Tello
    me = tello.Tello()

    # me.streamon()

    # while True:
    #     img = me.get_frame_read().frame
    #     cv2.imshow("Image", img)
    #     cv2.waitKey(1)

    # Conecta ao drone
    me.connect()

    # Imprime o nível de bateria
    print(f"Nível de bateria: {me.get_battery()}%")
    print("AAAAAH")

    # Decola o drone
    me.takeoff()

    # Aguarda 5 segundos no ar
    time.sleep(5)

    # Pousa o drone
    me.land()

    # Desconecta do drone
    me.end()


voo_simples()