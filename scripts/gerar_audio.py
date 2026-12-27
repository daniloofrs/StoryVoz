"""Gera a narração em MP3 pela ElevenLabs ou pelo Voice Studio local."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

import pronuncia
import voicestudio

ELEVENLABS = "https://api.elevenlabs.io"
# API local do Voice Studio (formato compatível com a da OpenAI).
VOICESTUDIO = f"{voicestudio.BASE}/v1/audio/speech"
# Semente das duas vozes preferidas no teste de escuta em português.
SEMENTE_PADRAO = 2
PERFIS_URL = f"{voicestudio.BASE}/profiles"
# Perfis opcionais que a pessoa pode criar no próprio Voice Studio.
PERFIS = {"female": "StoryVoz Feminina", "male": "StoryVoz Masculina"}
LIMITES = {"elevenlabs": 10000, "voicestudio": 4096}


def montar_pedido(texto, voz, chave=None, ferramenta="elevenlabs",
                  idioma="pt", semente=None, genero="female", descricao=None):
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
            # A masculina preferida foi gerada só com texto e semente.
            if genero == "male" and idioma == "pt":
                for campo in ("instruct", "language", "num_step"):
                    del corpo[campo]
            # Uma voz descrita pela pessoa substitui as preferidas.
            if descricao:
                corpo.update(instruct=descricao, language=idioma, num_step=32)
    if semente is not None:
        corpo["seed"] = semente
    return urllib.request.Request(url, json.dumps(corpo).encode(), cabecalhos, method="POST")


def sementes(quantidade, primeira=SEMENTE_PADRAO):
    """A primeira é a preferida; as demais dão outras versões."""
    outras = [n for n in range(1, quantidade + 1) if n != primeira]
    return [primeira] + outras[:quantidade - 1]


def nomes_de_saida(saida, quantidade):
    if quantidade == 1:
        return [saida]
    base, extensao = os.path.splitext(saida)
    return [f"{base}-{n}{extensao}" for n in range(1, quantidade + 1)]


def escolher_voz(voz, genero, idioma, existentes):
    """Troca a voz padrão pelo perfil da StoryVoz, se ele existir.

    As referências são em português, por isso não valem para outros idiomas.
    """
    perfil = PERFIS[genero]
    if voz == "default" and idioma == "pt" and perfil in existentes:
        return perfil
    return voz


def listar_perfis():
    try:
        with urllib.request.urlopen(PERFIS_URL, timeout=30) as resposta:
            return {perfil["name"] for perfil in json.load(resposta)}
    except (OSError, ValueError, KeyError, TypeError):
        return set()  # sem a lista, segue com a voz padrão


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
    parser.add_argument("--sem-perfil", action="store_true",
                        help="ignora os perfis StoryVoz do Voice Studio")
    parser.add_argument("--descricao",
                        help='outra voz, como "male, middle-aged, low pitch" (só no Voice Studio)')
    parser.add_argument("--sem-dicionario", action="store_true",
                        help="não aplica o dicionário de pronúncia")
    parser.add_argument("--semente", type=int, help="troque o número para gerar outra versão")
    voicestudio.adicionar_confirmacao(
        parser, "autoriza gastar créditos na ElevenLabs ou usar o Voice Studio")
    parser.add_argument("--variacoes", type=int, choices=range(1, 6), default=1,
                        help="versões para escolher (só no Voice Studio)")
    args = parser.parse_args()
    if args.variacoes > 1 and args.ferramenta == "elevenlabs":
        parser.error("--variacoes é só para o Voice Studio, para não gastar créditos à toa")

    with open(args.arquivo, encoding="utf-8-sig") as arquivo:
        texto = arquivo.read().strip()
    if not texto:
        sys.exit("O roteiro está vazio.")
    if not args.sem_dicionario:
        try:
            texto = pronuncia.aplicar(texto, pronuncia.carregar())
        except (OSError, ValueError) as erro:
            sys.exit(f"Não consegui ler {pronuncia.CAMINHO}: {erro}")
    saidas = nomes_de_saida(args.saida, args.variacoes)
    for saida in saidas:
        if os.path.exists(saida):
            sys.exit(f"{saida} já existe. Escolha outro nome em --saida.")
    limite = LIMITES[args.ferramenta]
    if len(texto) > limite:
        sys.exit(f"Roteiro longo demais: o limite é de {limite} caracteres.")
    chave = None
    if args.ferramenta == "voicestudio":
        voicestudio.exigir_confirmacao(args.confirmar)
    else:
        if args.voz == "default":
            sys.exit("Informe a voz com --voz.")
        if not args.confirmar:
            sys.exit(f"Isso vai gastar créditos ({len(texto)} caracteres). Rode de novo com --confirmar.")
        chave = os.environ.get("ELEVENLABS_API_KEY")
        if not chave:
            sys.exit("Defina a variável de ambiente ELEVENLABS_API_KEY.")

    voz = args.voz
    if args.ferramenta == "voicestudio" and not (args.sem_perfil or args.descricao):
        voz = escolher_voz(voz, args.genero, args.idioma, listar_perfis())
        if voz != args.voz:
            print(f"Usando o perfil {voz}")
    if args.variacoes == 1:
        lista = [args.semente]
    else:
        lista = sementes(args.variacoes, SEMENTE_PADRAO if args.semente is None else args.semente)
    try:
        for saida, semente in zip(saidas, lista):
            pedido = montar_pedido(texto, voz, chave, args.ferramenta,
                                   args.idioma, semente, args.genero,
                                   args.descricao)
            audio = baixar(pedido)
            with open(saida, "wb") as arquivo:
                arquivo.write(audio)
            print(f"Narração salva em {saida}")
    except urllib.error.HTTPError as erro:
        if args.ferramenta == "voicestudio":
            sys.exit(f"O Voice Studio recusou o pedido (HTTP {erro.code}). Confira o nome da voz.")
        sys.exit(f"A ElevenLabs recusou o pedido (HTTP {erro.code}). Se a voz é da biblioteca, adicione-a em My Voices e confira o plano.")
    except urllib.error.URLError as erro:
        if args.ferramenta == "voicestudio":
            sys.exit("Não encontrei o Voice Studio. Abra o programa e tente de novo.")
        sys.exit(f"Não foi possível conectar: {erro.reason}")


if __name__ == "__main__":
    main()
