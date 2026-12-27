"""O que os scripts têm em comum ao usar o Voice Studio."""
import sys

BASE = "http://127.0.0.1:3900"
PERGUNTA = (
    "Você quer mesmo usar o Voice Studio? Ele pode preencher um bom espaço no seu "
    "computador (de 5 a 10 GB) e demora um pouco para gerar as vozes."
)


def adicionar_confirmacao(parser, ajuda="a pessoa já respondeu que quer usar o Voice Studio"):
    parser.add_argument("--confirmar", action="store_true", help=ajuda)


def exigir_confirmacao(confirmado):
    """Trava de segurança: a pergunta não pode ser pulada por esquecimento."""
    if not confirmado:
        sys.exit(f"{PERGUNTA}\nSe a pessoa disser que sim, rode de novo com --confirmar.")
