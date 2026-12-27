import array
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from narrar_conferido import aparar, dividir_frases, juntar


class NarrarTest(unittest.TestCase):
    def test_pergunta_vai_com_a_resposta(self):
        self.assertEqual(dividir_frases("Quer testar? Comente voz. Até logo."),
                         ["Quer testar? Comente voz.", "Até logo."])

    def test_nao_corta_sigla(self):
        self.assertEqual(dividir_frases("Qual voz de I.A. eu uso?"),
                         ["Qual voz de I.A. eu uso?"])

    def test_apara_o_silencio(self):
        amostras = array.array("h", [0] * 100 + [9000] * 10 + [0] * 100)
        self.assertEqual(len(aparar(amostras, 100, folga=0.05)), 19)

    def test_junta_com_pausa(self):
        with tempfile.TemporaryDirectory() as pasta:
            trecho = Path(pasta) / "a.wav"
            with wave.open(str(trecho), "wb") as audio:
                audio.setparams((1, 2, 1000, 0, "NONE", ""))
                audio.writeframes(array.array("h", [9000] * 1000).tobytes())
            destino = Path(pasta) / "b.wav"
            juntar([trecho, trecho], destino, pausa=0.5)
            with wave.open(str(destino)) as audio:
                self.assertEqual(audio.getnframes(), 2500)


if __name__ == "__main__":
    unittest.main()
