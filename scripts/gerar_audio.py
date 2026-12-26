"""Gera a narração em MP3 pela ElevenLabs ou pelo Voice Studio local."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

ELEVENLABS = "https://api.elevenlabs.io"
# API local do Voice Studio (formato compatível com a da OpenAI).
VOICESTUDIO = "http://127.0.0.1:3900/v1/audio/speech"
# Configuração que soou melhor no teste de escuta em português (voz feminina).
SEMENTE_PADRAO = 2
LIMITES = {"elevenlabs": 10000, "voicestudio": 4096}


def montar_pedido(texto, voz, chave=None, ferramenta="elevenlabs",
                  idioma="pt", semente=None, genero="female"):
    cabecalhos = {"Content-Type": "application/json"}
    if ferramenta == "elevenlabs":
        url = f"{ELEVENLABS}/v1/text-to-speech/{urllib.parse.quote(voz, safe='')}?output_format=mp3_44100_128"
        corpo = {"text": texto, "model_id": "eleven_multilingual_v2"}
        cabecalhos["xi-api-key"] = chave
    else:
        url = VOICESTUDIO
        # Sem o idioma, o sotaque fica por conta do modelo. 32 passos é o
        # nível de qualidade documentado (o padrão do programa é 16).
        corpo = {"model": "tts-1", "input": texto, "voice": voz,
                 "response_format": "mp3", "language": idioma, "num_step": 32}
        # Só a voz padrão é descrita: um perfil clonado já tem a própria voz.
        if voz == "default":
            corpo["instruct"] = f"{genero}, young adult, moderate pitch"
            if semente is None:
                semente = SEMENTE_PADRAO
    if semente is not None:
        corpo["seed"] = semente
    return urllib.request.Request(url, json.dumps(corpo).encode(), cabecalhos, method="POST")


def baixar(pedido):
    with urllib.request.urlopen(pedido, timeout=300) as resposta:
        return resposta.read()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="roteiro em texto (UTF-8)")
    parser.add_argument("--ferramenta", choices=LIMITES, default="elevenlabs")
    parser.add_argument("--voz", default="default", help="voice_id (obrigatório na ElevenLabs)")
    parser.add_argument("--saida", default="narracao.mp3")
    parser.add_argument("--idioma", choices=["pt", "en", "es", "fr", "it"], default="pt",
                        help="idioma do roteiro (usado no Voice Studio)")
    parser.add_argument("--genero", choices=["female", "male"], default="female",
                        help="tipo da voz padrão do Voice Studio")
    parser.add_argument("--semente", type=int, help="troque o número para gerar outra versão")
    parser.add_argument("--confirmar", action="store_true", help="autoriza gastar créditos")
    args = parser.parse_args()

    with open(args.arquivo, encoding="utf-8-sig") as arquivo:
        texto = arquivo.read().strip()
    if not texto:
        sys.exit("O roteiro está vazio.")
    if os.path.exists(args.saida):
        sys.exit(f"{args.saida} já existe. Escolha outro nome em --saida.")
    limite = LIMITES[args.ferramenta]
    if len(texto) > limite:
        sys.exit(f"Roteiro longo demais: o limite é de {limite} caracteres.")
    chave = None
    if args.ferramenta == "elevenlabs":
        if args.voz == "default":
            sys.exit("Informe a voz com --voz.")
        if not args.confirmar:
            sys.exit(f"Isso vai gastar créditos ({len(texto)} caracteres). Rode de novo com --confirmar.")
        chave = os.environ.get("ELEVENLABS_API_KEY")
        if not chave:
            sys.exit("Defina a variável de ambiente ELEVENLABS_API_KEY.")

    try:
        audio = baixar(montar_pedido(texto, args.voz, chave, args.ferramenta,
                                     args.idioma, args.semente, args.genero))
    except urllib.error.HTTPError as erro:
        if args.ferramenta == "voicestudio":
            sys.exit(f"O Voice Studio recusou o pedido (HTTP {erro.code}). Confira o nome da voz.")
        sys.exit(f"A ElevenLabs recusou o pedido (HTTP {erro.code}). Se a voz é da biblioteca, adicione-a em My Voices e confira o plano.")
    except urllib.error.URLError as erro:
        if args.ferramenta == "voicestudio":
            sys.exit("Não encontrei o Voice Studio. Abra o programa e tente de novo.")
        sys.exit(f"Não foi possível conectar: {erro.reason}")

    with open(args.saida, "wb") as arquivo:
        arquivo.write(audio)
    print(f"Narração salva em {args.saida}")


if __name__ == "__main__":
    main()
