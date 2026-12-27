"""Leitura do roteiro, com mensagens claras quando algo dá errado."""
import sys


def decodificar(bruto):
    """Aceita UTF-8 e também o que o Bloco de Notas e o PowerShell podem salvar."""
    if bruto.startswith((b"\xff\xfe", b"\xfe\xff")):
        return bruto.decode("utf-16")
    try:
        return bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        return bruto.decode("cp1252", errors="replace")


def ler(caminho):
    try:
        with open(caminho, "rb") as arquivo:
            texto = decodificar(arquivo.read()).strip()
    except OSError:
        sys.exit(f"Não consegui abrir o arquivo {caminho}.")
    if not texto:
        sys.exit("O roteiro está vazio.")
    return texto
