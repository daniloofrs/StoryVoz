# Narração conferida (Voice Studio)

Use sempre que for entregar uma narração do Voice Studio. Com o programa aberto:

    python scripts/narrar_conferido.py roteiro.txt --voz "Minha Voz" --saida narracao.mp3

Sem `--voz`, valem as narrações padrão (`--genero female` ou `male`).

## O que ele faz

1. Separa o roteiro em frases; a pergunta vai junto com a resposta.
2. Grava cada frase 3 vezes (`--tentativas`), ou até o dobro se nenhuma passar.
3. Transcreve cada gravação e procura pronúncia diferente, travamento, demora, fala arrastada ou atropelada e palavra pouco clara.
4. Junta as melhores com a mesma pausa entre elas.

## Depois

- Linhas com **CONFERIR** ainda têm um defeito medido. Mostre à pessoa. Para pronúncia, use o dicionário ([pronuncia.md](pronuncia.md)) ou reescreva a frase, e rode de novo com outro nome em `--saida`.
- **A conferência não garante uma narração perfeita.** A transcrição também erra e não julga se a voz soa natural. Peça sempre para a pessoa ouvir.
- Se for gerar legendas, use o áudio final com `gerar_legendas.py --audio`.

## Requisitos

`ffmpeg` e `faster-whisper` (`pip install faster-whisper`). A primeira vez baixa um modelo de cerca de 500 MB: peça o aval da pessoa antes de usar `--baixar-modelo`.

Para medir um áudio pronto, inclusive da ElevenLabs, sem gravar nada:

    python scripts/narrar_conferido.py roteiro.txt --so-conferir narracao.mp3
