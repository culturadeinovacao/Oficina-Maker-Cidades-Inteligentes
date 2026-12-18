"""Medição de distância por ultrassom com HC-SR04."""

from machine import Pin, time_pulse_us
from utime import sleep_us

TEMPERATURA_C = 20
FATOR_CALIBRACAO = 1.01
TIMEOUT_US = 30000


def sensor(a, b):
    """Retorna a distância calibrada em cm ou None se não houver eco válido."""
    trigger = Pin(a, Pin.OUT)
    echo = Pin(b, Pin.IN)

    # Velocidade do som no ar (m/s), aproximada em função da temperatura.
    velocidade_ms = 331.3 + 0.606 * TEMPERATURA_C
    velocidade_cm_us = velocidade_ms / 10000

    # Pulso de disparo de 10 microssegundos.
    trigger.low()
    sleep_us(2)
    trigger.high()
    sleep_us(10)
    trigger.low()

    # Mede a duração do pulso ECHO com limite de espera.
    duracao_us = time_pulse_us(echo, 1, TIMEOUT_US)
    if duracao_us <= 0:
        return None

    # A onda sonora percorre a distância até o objeto e retorna.
    distancia = (duracao_us * velocidade_cm_us) / 2
    return distancia / FATOR_CALIBRACAO
