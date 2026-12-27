"""Deixa uma narração no volume usado como referência nas redes (-14 LUFS)."""
import argparse
import json
import os
import re
import subprocess
import sys

ALVO = "loudnorm=I=-14:TP=-1.5:LRA=11"


def ler_medidas(saida):
    """Lê o bloco JSON que o filtro loudnorm do ffmpeg escreve no fim."""
    blocos = re.findall(r"\{[^{}]*\}", saida)
    if not blocos:
        raise ValueError("o ffmpeg não devolveu as medidas de volume")
    return json.loads(blocos[-1])


def montar_filtro(medidas):
    """Segunda passada: com as medidas, o ajuste é um ganho só, sem achatar a voz."""
    if medidas["input_i"] == "-inf":
        raise ValueError("o áudio está mudo")
    return (f"{ALVO}:measured_I={medidas['input_i']}:measured_TP={medidas['input_tp']}"
            f":measured_LRA={medidas['input_lra']}:measured_thresh={medidas['input_thresh']}"
            f":offset={medidas['target_offset']}:linear=true")


def ajustar(entrada, saida):
    """Mede e ajusta. Devolve o volume que o áudio tinha, em LUFS."""
    medicao = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(entrada),
         "-af", f"{ALVO}:print_format=json", "-f", "null", "-"],
        capture_output=True, encoding="utf-8", errors="replace", check=True)
    medidas = ler_medidas(medicao.stderr)
    qualidade = [] if str(saida).lower().endswith(".wav") else ["-b:a", "192k"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(entrada),
                    "-af", montar_filtro(medidas), "-ar", "44100", *qualidade, str(saida)],
                   check=True)
    return float(medidas["input_i"])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio")
    parser.add_argument("--saida", required=True)
    args = parser.parse_args()
    if not os.path.isfile(args.audio):
        sys.exit("Não encontrei o áudio.")
    if os.path.exists(args.saida):
        sys.exit(f"{args.saida} já existe. Escolha outro nome em --saida.")
    try:
        antes = ajustar(args.audio, args.saida)
    except FileNotFoundError:
        sys.exit("Não encontrei o ffmpeg.")
    except (subprocess.CalledProcessError, ValueError) as erro:
        sys.exit(f"Não consegui ajustar o volume: {erro}")
    print(f"Volume ajustado de {antes:.1f} para -14 LUFS em {args.saida}")


if __name__ == "__main__":
    main()
