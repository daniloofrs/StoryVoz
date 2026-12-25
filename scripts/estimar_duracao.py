"""Estima a duração da narração de um roteiro em português."""
import argparse
import sys

# Palavras por minuto: valores aproximados, variam conforme a voz.
RITMOS = {"lento": 130, "normal": 150, "rapido": 170}


def estimar(texto, ritmo="normal"):
    palavras = len(texto.split())
    segundos = round(palavras * 60 / RITMOS[ritmo])
    return palavras, segundos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="arquivo de texto com o roteiro (UTF-8)")
    parser.add_argument("--ritmo", choices=RITMOS, default="normal")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    with open(args.arquivo, encoding="utf-8-sig") as arquivo:
        palavras, segundos = estimar(arquivo.read(), args.ritmo)
    print(f"{palavras} palavras, cerca de {segundos} segundos ({args.ritmo})")


if __name__ == "__main__":
    main()
