---
name: storyvoz
description: Ajuda a escolher a melhor narração com voz de IA (ElevenLabs) para um vídeo. Use quando a pessoa pedir voz, narrador ou narração para Reels, Shorts, TikTok, YouTube ou outro vídeo.
---

# StoryVoz

Responda sempre em português do Brasil, em linguagem simples.

## 1. Entenda o vídeo

Pergunte apenas o que a pessoa ainda não contou:

1. **Roteiro ou tema:** o texto pronto, ou o assunto do vídeo.
2. **Plataforma:** Reels, Shorts, TikTok ou YouTube longo.
3. **Público:** para quem é o vídeo.
4. **Tom:** por exemplo, animado, calmo, sério ou divertido.
5. **Voz:** preferência de voz feminina, masculina ou tanto faz.
6. **Uso:** é comercial (vende, divulga ou monetiza)?

## Limites

- Você não ouve o áudio. Escolha pelas informações de cada voz e peça para a pessoa ouvir as amostras.
- Não ajude a imitar ou clonar a voz de uma pessoa real sem autorização.

## 2. Estime a duração

Se houver roteiro, salve em um arquivo de texto e rode, a partir da pasta desta skill:

    python scripts/estimar_duracao.py roteiro.txt --ritmo normal

Os ritmos são `lento`, `normal` e `rapido`. O resultado é uma estimativa.

## 3. Defina o estilo

Consulte [references/plataformas.md](references/plataformas.md) para escolher o ritmo e o tipo de voz.

## 4. Ajuste o roteiro

Ofereça uma versão adaptada para fala, seguindo [references/roteiro.md](references/roteiro.md).
