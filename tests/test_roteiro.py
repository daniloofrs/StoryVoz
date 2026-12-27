import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from roteiro import decodificar, ler


class RoteiroTest(unittest.TestCase):
    def test_aceita_as_codificacoes_do_windows(self):
        for codificacao in ("utf-8", "utf-8-sig", "utf-16", "cp1252"):
            with self.subTest(codificacao):
                self.assertEqual(decodificar("narração".encode(codificacao)), "narração")

    def test_arquivo_ausente_ou_vazio_da_mensagem_clara(self):
        with tempfile.TemporaryDirectory() as pasta:
            vazio = Path(pasta) / "vazio.txt"
            vazio.write_text(" \n")
            with self.assertRaisesRegex(SystemExit, "vazio"):
                ler(vazio)
            with self.assertRaisesRegex(SystemExit, "abrir"):
                ler(Path(pasta) / "nada.txt")


if __name__ == "__main__":
    unittest.main()
