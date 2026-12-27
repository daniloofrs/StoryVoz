# StoryVoz

![Testes](https://github.com/gabriellcs7/StoryVoz/actions/workflows/testes.yml/badge.svg)

Skill para o Claude que ajuda a escolher a melhor narração com voz de IA para o seu vídeo (Reels, Shorts, YouTube).

> Em desenvolvimento.

## O que ela vai fazer

1. Perguntar sobre o vídeo: roteiro ou tema, plataforma, público e tom.
2. Analisar o roteiro e estimar a duração da fala.
3. Buscar vozes na biblioteca da ElevenLabs.
4. Indicar de 3 a 5 opções, com amostra, motivo da escolha e condições de uso.

## Ferramentas

- **ElevenLabs** (primeira opção): busca e recomenda vozes da biblioteca. Pela API, exige plano pago.
- **[Voice Studio](https://github.com/debpalash/VoiceStudio)** (sem assinatura): programa de terceiros que gera e clona vozes no seu computador. O modelo padrão não permite uso comercial.

Clone apenas a sua voz ou a de quem autorizou.

## Também faz

- Legendas `.srt` a partir do roteiro, sincronizadas com o áudio quando há `ffmpeg`.
- Dicionário de pronúncia para nomes e siglas.
- Narração conferida: grava cada frase várias vezes e mede pronúncia, travamentos e ritmo.
- Página para ouvir e comparar as vozes.
- Narração em MP3 pela ElevenLabs (com sua confirmação) ou pelo Voice Studio.

## Sua própria voz

Com o Voice Studio, a skill ensina a gravar, cria o perfil da sua voz e narra o roteiro com ela. Só com autorização de quem é dono da voz.

## Idiomas

Português, inglês, espanhol, francês e italiano.

## Limite importante

A skill não ouve o áudio. Ela escolhe pelas informações de cada voz (idioma, sotaque, tom e uso indicado). Ouça as amostras antes de decidir.

## Como instalar

Copie esta pasta para `~/.claude/skills/storyvoz`. Precisa de Python 3.

## Chave da ElevenLabs

Crie a chave em https://elevenlabs.io/app/developers/api-keys e guarde na variável de ambiente `ELEVENLABS_API_KEY`. Nunca coloque a chave no código.

## Como usar

Peça ao Claude: "me ajude a escolher a narração do meu Reels".

## Testes

    python -m unittest discover -s tests

## Licença

[MIT](LICENSE)
