import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from volume import ler_medidas, montar_filtro

SAIDA = """[Parsed_loudnorm_0 @ 000]
{
    "input_i" : "-23.10",
    "input_tp" : "-4.20",
    "input_lra" : "3.00",
    "input_thresh" : "-33.20",
    "target_offset" : "0.10"
}
"""


class VolumeTest(unittest.TestCase):
    def test_usa_as_medidas_na_segunda_passada(self):
        filtro = montar_filtro(ler_medidas(SAIDA))
        self.assertIn("I=-14", filtro)
        self.assertIn("measured_I=-23.10", filtro)
        self.assertIn("linear=true", filtro)

    def test_audio_mudo_ou_saida_estranha(self):
        with self.assertRaises(ValueError):
            montar_filtro({"input_i": "-inf"})
        with self.assertRaises(ValueError):
            ler_medidas("nada")


if __name__ == "__main__":
    unittest.main()
