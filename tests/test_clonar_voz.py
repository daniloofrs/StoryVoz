import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from clonar_voz import problema_na_gravacao
from voicestudio import montar_formulario


class ClonarTest(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.pasta = Path(pasta.name)

    def gravacao(self, segundos):
        caminho = self.pasta / "voz.wav"
        with wave.open(str(caminho), "wb") as audio:
            audio.setparams((1, 2, 8000, 0, "NONE", ""))
            audio.writeframes(b"\0\0" * 8000 * segundos)
        return caminho

    def test_aceita_duracao_boa(self):
        self.assertIsNone(problema_na_gravacao(self.gravacao(15)))

    def test_recusa_curta_longa_e_inexistente(self):
        self.assertIn("10 a 20", problema_na_gravacao(self.gravacao(2)))
        self.assertIn("10 a 20", problema_na_gravacao(self.gravacao(30)))
        self.assertIsNotNone(problema_na_gravacao(self.pasta / "nada.wav"))

    def test_formulario_leva_campos_e_audio(self):
        corpo, cabecalhos = montar_formulario({"name": "Minha Voz"}, self.gravacao(10))
        self.assertIn(b"Minha Voz", corpo)
        self.assertIn(b'name="ref_audio"', corpo)
        self.assertIn("boundary=", cabecalhos["Content-Type"])


if __name__ == "__main__":
    unittest.main()
