"""Oficina Maker: Cidades Inteligentes — sinalização por distância."""

from machine import Pin
from utime import sleep
from sensor import sensor

TRIGGER = 15
ECHO = 14
LIMITE_ATENCAO = 250  # cm
LIMITE_ALERTA = 380   # cm

led_verde = Pin(13, Pin.OUT)
led_amarelo = Pin(12, Pin.OUT)
led_vermelho = Pin(11, Pin.OUT)


def classificar_distancia(distancia):
    """Traduz a leitura do sensor em um estado de sinalização."""
    if distancia is None:
        return "erro"
    elif distancia >= LIMITE_ALERTA:
        return "alerta"
    elif distancia >= LIMITE_ATENCAO:
        return "atencao"
    else:
        return "normal"


def desligar_leds():
    led_verde.low()
    led_amarelo.low()
    led_vermelho.low()


def sinalizar(estado):
    desligar_leds()

    if estado == "erro":
        # Falha de medição: todos piscam juntos, sem indicar normalidade.
        for led in (led_verde, led_amarelo, led_vermelho):
            led.high()
        sleep(0.3)
        desligar_leds()
        sleep(0.3)
    elif estado == "alerta":
        led_vermelho.high()
        sleep(0.15)
        led_vermelho.low()
        sleep(0.15)
    elif estado == "atencao":
        led_amarelo.high()
        sleep(0.5)
        led_amarelo.low()
        sleep(0.5)
    else:
        led_verde.high()


def main():
    while True:
        distancia = sensor(TRIGGER, ECHO)
        estado = classificar_distancia(distancia)

        if distancia is None:
            print("Sem eco válido")
        else:
            print("Distância: {:.2f} cm | Estado: {}".format(distancia, estado))

        sinalizar(estado)
        sleep(0.2)


if __name__ == "__main__":
    main()
