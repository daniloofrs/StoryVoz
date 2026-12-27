# Narração conferida (Voice Studio)

Use sempre que for entregar uma narração do Voice Studio. Com o programa aberto:

    python scripts/narrar_conferido.py roteiro.txt --confirmar --genero female --saida narracao.mp3

Troque `--genero` por `--voz "Minha Voz"` para um perfil, ou por `--amostra` e `--texto-amostra` para uma voz escolhida em [outras-vozes.md](outras-vozes.md).

## O que ele faz

1. Separa o roteiro em frases; a pergunta vai junto com a resposta.
2. Grava cada frase 3 vezes (`--tentativas`), ou até o dobro se nenhuma passar.
3. Transcreve cada gravação e procura pronúncia diferente, travamento, demora, fala arrastada ou atropelada e palavra pouco clara.
4. Junta as melhores com a mesma pausa entre elas.

Conte com cerca de meio minuto por frase com placa de vídeo, e bem mais sem ela. Avise a pessoa antes de começar.

## Depois

- Linhas com **CONFERIR** ainda têm um defeito medido. Mostre à pessoa. Para pronúncia, use o dicionário ([pronuncia.md](pronuncia.md)) ou reescreva a frase, e rode de novo com outro nome em `--saida`.
- **A conferência não garante uma narração perfeita.** A transcrição também erra e não julga se a voz soa natural. Peça sempre para a pessoa ouvir.
- Os limites de ritmo foram ajustados em português. Em outros idiomas, trate os avisos de fala arrastada ou atropelada como dica.

## Requisitos

`ffmpeg` e `faster-whisper` (`pip install faster-whisper`). A primeira vez baixa um modelo de cerca de 500 MB: peça o aval da pessoa antes de usar `--baixar-modelo`.

Para medir um áudio pronto, inclusive da ElevenLabs, sem gravar nada:

    python scripts/narrar_conferido.py roteiro.txt --so-conferir narracao.mp3
