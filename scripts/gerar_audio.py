"""Gera a narração em MP3 pela ElevenLabs."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

ELEVENLABS = "https://api.elevenlabs.io"


def montar_pedido(texto, voz, chave):
    url = f"{ELEVENLABS}/v1/text-to-speech/{urllib.parse.quote(voz, safe='')}?output_format=mp3_44100_128"
    corpo = {"text": texto, "model_id": "eleven_multilingual_v2"}
    cabecalhos = {"Content-Type": "application/json", "xi-api-key": chave}
    return urllib.request.Request(url, json.dumps(corpo).encode(), cabecalhos, method="POST")


def baixar(pedido):
    with urllib.request.urlopen(pedido, timeout=300) as resposta:
        return resposta.read()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="roteiro em texto (UTF-8)")
    parser.add_argument("--voz", required=True, help="voice_id")
    parser.add_argument("--saida", default="narracao.mp3")
    parser.add_argument("--confirmar", action="store_true", help="autoriza gastar créditos")
    args = parser.parse_args()

    with open(args.arquivo, encoding="utf-8-sig") as arquivo:
        texto = arquivo.read().strip()
    if not texto:
        sys.exit("O roteiro está vazio.")
    if os.path.exists(args.saida):
        sys.exit(f"{args.saida} já existe. Escolha outro nome em --saida.")
    if len(texto) > 10000:
        sys.exit("Roteiro longo demais: o limite é de 10000 caracteres.")
    if not args.confirmar:
        sys.exit(f"Isso vai gastar créditos ({len(texto)} caracteres). Rode de novo com --confirmar.")
    chave = os.environ.get("ELEVENLABS_API_KEY")
    if not chave:
        sys.exit("Defina a variável de ambiente ELEVENLABS_API_KEY.")

    try:
        audio = baixar(montar_pedido(texto, args.voz, chave))
    except urllib.error.HTTPError as erro:
        sys.exit(f"A ElevenLabs recusou o pedido (HTTP {erro.code}). Se a voz é da biblioteca, adicione-a em My Voices e confira o plano.")
    except urllib.error.URLError as erro:
        sys.exit(f"Não foi possível conectar: {erro.reason}")

    with open(args.saida, "wb") as arquivo:
        arquivo.write(audio)
    print(f"Narração salva em {args.saida}")


if __name__ == "__main__":
    main()
