import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from estimar_duracao import ajuste_para_meta, contar, estimar


class EstimarTest(unittest.TestCase):
    def test_um_minuto_no_ritmo_normal(self):
        self.assertEqual(estimar("oi " * 150), (150, 60))

    def test_ritmo_rapido_dura_menos(self):
        texto = "oi " * 100
        self.assertLess(estimar(texto, "rapido")[1], estimar(texto, "lento")[1])

    def test_roteiro_vazio(self):
        self.assertEqual(estimar(""), (0, 0))

    def test_meta_pede_cortar_ou_acrescentar(self):
        self.assertEqual(ajuste_para_meta(100, 30), -25)
        self.assertEqual(ajuste_para_meta(50, 30), 25)
        self.assertEqual(ajuste_para_meta(75, 30), 0)

    def test_singular_e_plural(self):
        self.assertEqual(contar(1), "1 palavra")
        self.assertEqual(contar(2), "2 palavras")
        self.assertEqual(contar(1, "segundo"), "1 segundo")


if __name__ == "__main__":
    unittest.main()
