"""Guarda as frases de uma narração, para refazer só as que precisarem."""
import json
import shutil
from pathlib import Path

INDICE = "narracao.json"


def pasta_de(narracao):
    """A pasta de frases que acompanha uma narração (ou a própria pasta)."""
    narracao = Path(narracao)
    return narracao if narracao.is_dir() else narracao.with_name(f"{narracao.stem}-frases")


def abrir(narracao):
    """Devolve a pasta e os dados guardados."""
    pasta = pasta_de(narracao)
    return pasta, json.loads((pasta / INDICE).read_text(encoding="utf-8"))


class Guardadas:
    """Salva a cada frase pronta, para nada se perder se algo falhar no meio."""

    def __init__(self, pasta, voz, genero, idioma, amostra=None):
        self.pasta = Path(pasta)
        self.pasta.mkdir(parents=True)
        self.dados = {"voz": voz, "genero": genero, "idioma": idioma, "amostra": None,
                      "texto_amostra": None, "frases": {}}
        if amostra:
            nome = f"amostra{Path(amostra[0]).suffix}"
            shutil.copyfile(amostra[0], self.pasta / nome)
            self.dados.update(amostra=nome, texto_amostra=amostra[1])
        self.salvar()

    def salvar(self):
        (self.pasta / INDICE).write_text(
            json.dumps(self.dados, ensure_ascii=False, indent=2), encoding="utf-8")

    def guardar(self, numero, falada, arquivo, semente, problemas):
        nome = f"{numero:02d}.wav"
        shutil.copyfile(arquivo, self.pasta / nome)
        self.dados["frases"][str(numero)] = {
            "falada": falada, "arquivo": nome, "semente": semente, "problemas": problemas}
        self.salvar()

    def arquivos(self):
        frases = self.dados["frases"]
        return [self.pasta / frases[n]["arquivo"] for n in sorted(frases, key=int)]


def separar(itens, guardadas, refazer=()):
    """Divide os itens (número, frase, falada) entre reaproveitados e pendentes.

    Uma frase só é reaproveitada se a fala não mudou, mesmo que tenha trocado de lugar.
    Os pendentes levam a última semente usada, para a nova versão sair diferente.
    """
    por_fala = {}
    for dados in guardadas.values():
        por_fala.setdefault(dados["falada"], []).append(dados)
    prontos, pendentes = [], []
    for item in itens:
        iguais = por_fala.get(item[2])
        dados = iguais.pop(0) if iguais else None
        if dados and item[0] not in refazer:
            prontos.append((item, dados))
        else:
            pendentes.append((item, dados["semente"] if dados else 0))
    return prontos, pendentes
