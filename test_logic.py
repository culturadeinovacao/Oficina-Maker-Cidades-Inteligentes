"""Testes de lógica executáveis em Python 3 sem a placa (mocks de hardware)."""
import importlib
import math
import sys
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


class FakePin:
    OUT = 1
    IN = 0

    def __init__(self, number, mode):
        self.number = number
        self.mode = mode
        self.state = 0

    def low(self):
        self.state = 0

    def high(self):
        self.state = 1


fake_machine = types.ModuleType("machine")
fake_machine.Pin = FakePin
fake_machine.time_pulse_us = lambda pin, level, timeout: 10000
fake_utime = types.ModuleType("utime")
fake_utime.sleep = lambda duration: None
fake_utime.sleep_us = lambda duration: None
sys.modules["machine"] = fake_machine
sys.modules["utime"] = fake_utime
sensor_module = importlib.import_module("sensor")
app = importlib.import_module("main")


class SensorTests(unittest.TestCase):
    def test_conversao_de_unidades_e_calibracao(self):
        sensor_module.time_pulse_us = lambda pin, level, timeout: 10000
        resultado = sensor_module.sensor(15, 14)
        self.assertTrue(math.isclose(resultado, 171.71 / 1.01))

    def test_timeout(self):
        for retorno in (-1, -2, 0):
            sensor_module.time_pulse_us = lambda pin, level, timeout: retorno
            self.assertIsNone(sensor_module.sensor(15, 14))


class LogicTests(unittest.TestCase):
    def test_limites_e_erro(self):
        for distancia, estado in [
            (100, "normal"),
            (249.9, "normal"),
            (250, "atencao"),
            (379.9, "atencao"),
            (380, "alerta"),
            (400, "alerta"),
            (None, "erro"),
        ]:
            with self.subTest(distancia=distancia):
                self.assertEqual(app.classificar_distancia(distancia), estado)

    def test_estado_normal(self):
        app.sinalizar("normal")
        self.assertEqual(
            (app.led_verde.state, app.led_amarelo.state, app.led_vermelho.state),
            (1, 0, 0),
        )


if __name__ == "__main__":
    unittest.main()
