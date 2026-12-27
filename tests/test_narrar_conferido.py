import array
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from narrar_conferido import TEXTO_AMOSTRA, aparar, dividir_frases, juntar, nivelar, pedido_com_amostra


class NarrarTest(unittest.TestCase):
    def test_pergunta_vai_com_a_resposta(self):
        self.assertEqual(dividir_frases("Quer testar? Comente voz. Até logo."),
                         ["Quer testar? Comente voz.", "Até logo."])

    def test_pontuacao_do_espanhol(self):
        self.assertEqual(dividir_frases("Hola a todos. ¿Quieres probar? Comenta."),
                         ["Hola a todos.", "¿Quieres probar? Comenta."])

    def test_nao_corta_sigla(self):
        self.assertEqual(dividir_frases("Qual voz de I.A. eu uso?"),
                         ["Qual voz de I.A. eu uso?"])

    def test_pedido_leva_a_amostra_da_voz(self):
        with tempfile.TemporaryDirectory() as pasta:
            amostra = Path(pasta) / "voz.wav"
            amostra.write_bytes(b"RIFF-teste")
            pedido = pedido_com_amostra("Olá", amostra, TEXTO_AMOSTRA["pt"], "pt", 1)
        self.assertEqual(pedido.full_url, "http://127.0.0.1:3900/generate")
        self.assertIn(b"RIFF-teste", pedido.data)
        self.assertIn(TEXTO_AMOSTRA["pt"].encode(), pedido.data)

    def test_ha_amostra_para_cada_idioma(self):
        self.assertEqual(set(TEXTO_AMOSTRA), {"pt", "en", "es", "fr", "it"})

    def test_apara_o_silencio(self):
        amostras = array.array("h", [0] * 100 + [9000] * 10 + [0] * 100)
        self.assertEqual(len(aparar(amostras, 100, folga=0.05)), 19)

    def test_iguala_o_volume_sem_distorcer(self):
        baixa = nivelar(array.array("h", [1000, -1000] * 50))
        alta = nivelar(array.array("h", [9000, -9000] * 50))
        self.assertEqual(max(baixa), max(alta))
        com_pico = nivelar(array.array("h", [600] * 1000 + [30000]))
        self.assertLessEqual(max(com_pico), 32000)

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
