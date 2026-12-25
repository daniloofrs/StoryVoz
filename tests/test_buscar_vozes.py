import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from buscar_vozes import montar_url, resumir


class BuscarTest(unittest.TestCase):
    def test_url_ignora_filtros_vazios(self):
        url = montar_url(sotaque_local="")
        self.assertIn("language=pt", url)
        self.assertNotIn("locale", url)
        self.assertNotIn("gender", url)

    def test_url_inclui_genero(self):
        self.assertIn("gender=female", montar_url(genero="female"))

    def test_resumir_mantem_campos_e_descarta_extras(self):
        voz = resumir({"voices": [{"name": "Voz", "extra": 1}]})[0]
        self.assertEqual(voz["name"], "Voz")
        self.assertIsNone(voz["preview_url"])
        self.assertNotIn("extra", voz)


if __name__ == "__main__":
    unittest.main()
