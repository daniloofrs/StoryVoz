"""Cria no Voice Studio um perfil com a voz de uma gravação."""
import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
import wave
from pathlib import Path

import voicestudio

PERFIS_URL = f"{voicestudio.BASE}/profiles"
IDIOMAS = {"pt": "Portuguese", "en": "English", "es": "Spanish",
           "fr": "French", "it": "Italian"}
EXTENSOES = {".wav", ".mp3", ".m4a", ".flac", ".ogg"}
TEXTO_LEITURA = (
    "Oi, esta é a minha voz de verdade. Gosto de falar com calma e clareza. "
    "Hoje quero contar uma novidade: preparei um roteiro curto para o meu vídeo. "
    "Repare no ritmo, respire fundo e vamos gravar. "
    "Que bom ter você aqui até o final!"
)


def duracao(caminho):
    """Segundos da gravação, ou None quando não dá para medir."""
    if caminho.suffix.lower() == ".wav":
        try:
            with wave.open(str(caminho)) as audio:
                return audio.getnframes() / audio.getframerate()
        except (wave.Error, EOFError):
            pass
    try:    # m4a do Gravador de Som, mp3 e outros: só com o ffprobe instalado
        saida = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(caminho)], capture_output=True, text=True, check=True)
        return float(saida.stdout)
    except (OSError, subprocess.CalledProcessError, ValueError):
        return None


def problema_na_gravacao(caminho):
    """Devolve o que impede o uso da gravação, ou None."""
    caminho = Path(caminho)
    if not caminho.is_file():
        return "Não encontrei a gravação."
    if caminho.suffix.lower() not in EXTENSOES:
        return "Use um arquivo wav, mp3, m4a, flac ou ogg."
    segundos = duracao(caminho)
    if segundos is not None and not 5 <= segundos <= 20:
        return f"A gravação tem {segundos:.0f}s; grave de 10 a 20 segundos."
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gravacao", help="áudio de 10 a 20 segundos, só com a voz")
    parser.add_argument("--nome", default="Minha Voz")
    parser.add_argument("--texto", default=TEXTO_LEITURA,
                        help="o que foi falado na gravação (padrão: o texto do guia)")
    parser.add_argument("--idioma", choices=IDIOMAS, default="pt")
    parser.add_argument("--autorizado", action="store_true",
                        help="confirma que a voz é sua ou que o dono autorizou")
    voicestudio.adicionar_confirmacao(parser)
    args = parser.parse_args()
    voicestudio.exigir_confirmacao(args.confirmar)

    if not args.autorizado:
        sys.exit("Só clono com autorização. Confirme de quem é a voz e use --autorizado.")
    problema = problema_na_gravacao(args.gravacao)
    if problema:
        sys.exit(problema)

    try:
        with urllib.request.urlopen(PERFIS_URL, timeout=30) as resposta:
            nomes = {perfil["name"].lower() for perfil in json.load(resposta)}
        if args.nome.lower() in nomes:
            sys.exit(f'Já existe um perfil "{args.nome}". Escolha outro com --nome.')
        corpo, cabecalhos = voicestudio.montar_formulario(
            {"name": args.nome, "ref_text": args.texto, "language": IDIOMAS[args.idioma]},
            Path(args.gravacao),
        )
        pedido = urllib.request.Request(PERFIS_URL, corpo, cabecalhos, method="POST")
        with urllib.request.urlopen(pedido, timeout=300) as resposta:
            resposta.read()
    except urllib.error.HTTPError as erro:
        sys.exit(f"O Voice Studio recusou a gravação (HTTP {erro.code}).")
    except OSError:
        sys.exit(voicestudio.SEM_RESPOSTA)

    print(f'Perfil "{args.nome}" criado. Use --voz "{args.nome}" em narrar_conferido.py.')


if __name__ == "__main__":
    main()
