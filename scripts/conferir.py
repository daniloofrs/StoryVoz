"""Mede os defeitos de uma narração a partir do que foi ouvido nela.

Cada palavra ouvida é uma tupla (texto, início, fim, confiança).
"""
import difflib
import re
import unicodedata

PAUSA_NO_MEIO = 0.45    # segundos sem pontuação: travou
PAUSA_LONGA = 0.9       # segundos, mesmo com pontuação: demorou
RITMO_LENTO = 3.6       # sílabas por segundo de fala
RITMO_RAPIDO = 7.0
ERRO_TOLERADO = 0.08    # fração do texto que a transcrição pode errar
CONFIANCA_MINIMA = 0.35


UNIDADES = ("zero um dois três quatro cinco seis sete oito nove dez onze doze treze "
            "quatorze quinze dezesseis dezessete dezoito dezenove").split()
DEZENAS = "vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()


def por_extenso(numero):
    """Números até 99, em português; os maiores ficam em algarismos."""
    n = int(numero)
    if n < 20:
        return UNIDADES[n]
    if n < 100:
        return DEZENAS[n // 10 - 2] + (" e " + UNIDADES[n % 10] if n % 10 else "")
    return numero


def som(texto):
    """Só as letras, sem acentos nem repetições: aproxima grafias que soam igual."""
    texto = re.sub(r"\d+", lambda m: por_extenso(m.group(0)), texto.lower())
    texto = unicodedata.normalize("NFD", texto)
    letras = "".join(c for c in texto if c.isalnum())
    return re.sub(r"(\D)\1", r"\1", letras)


def silabas(texto):
    return len(re.findall(r"[aeiouáéíóúâêôãõàü]+", texto.lower()))


def taxa_de_erro(esperado, ouvido):
    a, b = som(esperado), som(ouvido)
    return 1 - difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def avaliar(texto, palavras, falado=None):
    """Devolve (nota, problemas). Nota 0 é o melhor possível.

    `falado` é o texto com o dicionário de pronúncia aplicado; vale o mais
    parecido com o que se ouviu, entre ele e o original.
    """
    if not palavras:
        return -100.0, ["não se ouviu fala"]
    problemas, nota = [], 0.0

    ouvido = " ".join(p[0].strip() for p in palavras)
    erro = min(taxa_de_erro(t, ouvido) for t in (texto, falado or texto))
    if erro > ERRO_TOLERADO:
        problemas.append(f'pronúncia: ouvi "{ouvido}"')
    nota -= 14 * erro

    pausado = 0.0
    for atual, proxima in zip(palavras, palavras[1:]):
        pausa = proxima[1] - atual[2]
        if pausa < 0.12:
            continue
        pausado += pausa
        pontuada = atual[0].rstrip().endswith((".", ",", "!", "?", ":", ";", "…"))
        limite = PAUSA_LONGA if pontuada else PAUSA_NO_MEIO
        if pausa > limite:
            tipo = "demora" if pontuada else "travamento"
            problemas.append(f'{tipo}: {pausa:.1f}s depois de "{atual[0].strip()}"')
            nota -= 1 + (pausa - limite)

    tempo = max(0.2, palavras[-1][2] - palavras[0][1] - pausado)
    ritmo = silabas(texto) / tempo
    if silabas(texto) >= 6:    # em frases muito curtas a conta não é confiável
        if ritmo < RITMO_LENTO:
            problemas.append(f"fala arrastada ({ritmo:.1f} sílabas/s)")
            nota -= RITMO_LENTO - ritmo
        elif ritmo > RITMO_RAPIDO:
            problemas.append(f"fala atropelada ({ritmo:.1f} sílabas/s)")
            nota -= ritmo - RITMO_RAPIDO

    fracas = [p[0].strip() for p in palavras if p[3] < CONFIANCA_MINIMA]
    if fracas:
        problemas.append("palavra pouco clara: " + ", ".join(fracas))
        nota -= 0.3 * len(fracas)
    return round(nota, 2), problemas
