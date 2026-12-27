---
name: storyvoz
description: Cria a narração de um vídeo com voz de IA, do roteiro ao áudio pronto. Ajusta o roteiro, ajuda a escolher a voz (ElevenLabs ou Voice Studio), clona a própria voz da pessoa, confere a narração e faz as legendas. Use quando a pessoa pedir voz, narrador, narração, legenda da narração ou clonagem da própria voz para Reels, Shorts, TikTok, YouTube ou outro vídeo.
---

# StoryVoz

Converse em português do Brasil, em linguagem simples, a não ser que a pessoa escreva em outro idioma. O roteiro fica no idioma da narração.

## Regras que valem sempre

- **Você não ouve o áudio.** Escolha pelas informações de cada voz, use a conferência e peça para a pessoa ouvir antes de publicar.
- **Só clone uma voz com autorização** de quem é dono dela. Não ajude a imitar outra pessoa.
- **Antes do Voice Studio, faça a pergunta do passo 4.** Sempre, mesmo que a pessoa já tenha pedido essa ferramenta ou que ela esteja nas preferências.
- **Salve os arquivos fora da pasta da skill:** rascunhos na pasta temporária, e o resultado onde a pessoa escolher.
- Rode os comandos a partir da pasta da skill, com o caminho completo dos arquivos no lugar de `roteiro.txt` e dos outros nomes.

## 1. Entenda o vídeo

Veja primeiro o que já está guardado, como explica [references/preferencias.md](references/preferencias.md):

    python scripts/preferencias.py mostrar

Pergunte de uma vez, e só o que ainda não souber:

1. **Roteiro ou tema.**
2. **Plataforma e duração:** Reels, Shorts, TikTok ou YouTube, e quantos segundos.
3. **Público e tom:** por exemplo, animado, calmo, sério ou divertido.
4. **Idioma e voz:** português, inglês, espanhol, francês ou italiano; feminina, masculina ou a própria.
5. **Uso comercial:** o vídeo vende, divulga ou monetiza?

## 2. Prepare o roteiro

Ajuste o texto para a fala com [references/roteiro.md](references/roteiro.md) e escolha o ritmo e o tipo de voz com [references/plataformas.md](references/plataformas.md). Confira a duração:

    python scripts/estimar_duracao.py roteiro.txt --ritmo normal --meta 30

Os ritmos são `lento`, `normal` e `rapido`. `--meta` é a duração desejada em segundos: ajuste e rode de novo até caber. É uma estimativa, menos precisa fora do português.

Ofereça **três opções de gancho** para o começo, seguindo [references/ganchos.md](references/ganchos.md). Dispense se a pessoa disser que o texto está fechado.

Peça a aprovação do texto antes de gerar qualquer áudio.

## 3. Escolha a ferramenta

Indique primeiro a **ElevenLabs** e pergunte se a pessoa tem assinatura paga. Se ela já disse qual ferramenta quer, siga a escolha dela.

| Situação | Caminho |
|---|---|
| Tem assinatura | ElevenLabs: [references/elevenlabs.md](references/elevenlabs.md) |
| Não tem, e o uso é pessoal | Voice Studio: passo 4 |
| Quer usar a própria voz, sem fins comerciais | Voice Studio: passo 4 |
| Não tem, e o uso é comercial | As três opções abaixo |

**Sem assinatura e com uso comercial**, explique que o modelo padrão do Voice Studio não permite esse uso e ofereça:

1. Assinar um plano pago da ElevenLabs, depois de conferir os termos.
2. Usar no Voice Studio um modelo que permita uso comercial, com a licença conferida pela própria pessoa.
3. Gravar a narração com a própria voz, sem IA.

Entregue o roteiro ajustado em qualquer caso.

## 4. Pergunte antes de usar o Voice Studio

Toda vez que o Voice Studio for escolhido, antes de instalar, abrir, clonar ou gerar, pergunte e **espere a resposta**:

> Você quer mesmo usar o Voice Studio? Ele pode preencher um bom espaço no seu computador (de 5 a 10 GB) e demora um pouco para gerar as vozes.

- **Sim:** siga para o passo 5 e use `--confirmar` nos comandos. Sem isso, os scripts param e mostram a pergunta.
- **Não:** volte às outras opções do passo 3.

Uma resposta vale para a narração em andamento, ou para a fila de roteiros: não repita a pergunta a cada nova versão do mesmo vídeo.

## 5. Narre no Voice Studio

Leia [references/voicestudio.md](references/voicestudio.md): instalação, licença e solução de problemas. Depois pergunte qual voz a pessoa prefere, se ela ainda não disse:

1. **Padrão feminina:** `--genero female`.
2. **Padrão masculina:** `--genero male`.
3. **Outra voz:** siga [references/outras-vozes.md](references/outras-vozes.md).
4. **A própria voz:** siga [references/clonar-minha-voz.md](references/clonar-minha-voz.md).

Com o programa aberto, gere a narração já conferida:

    python scripts/narrar_conferido.py roteiro.txt --confirmar --genero female --saida narracao.mp3

O script grava cada frase pelo menos 3 vezes, mede os defeitos e junta as melhores versões. Veja [references/conferencia.md](references/conferencia.md) para entender o resultado e o que instalar. Fora do português, informe `--idioma`.

**Mais de um roteiro:** siga [references/varios-roteiros.md](references/varios-roteiros.md), que narra todos em sequência.

## 6. Entregue

- Mostre o arquivo, diga quais frases ficaram marcadas como **CONFERIR** e peça para a pessoa ouvir.
- **Escolher de ouvido:** ofereça a página `escolher.html`, que fica na pasta `narracao-frases`. A pessoa ouve as versões de cada frase e troca a que quiser, sem gravar de novo.
- **Nenhuma versão ficou boa:** refaça só essa frase, com `--aproveitar` e `--refazer`, como em [references/conferencia.md](references/conferencia.md).
- **Palavra falada errado:** ensine a pronúncia com [references/pronuncia.md](references/pronuncia.md) e use `--aproveitar`: só as frases com essa palavra são gravadas de novo.
- **Legendas**, se a pessoa quiser, feitas a partir do áudio final:

      python scripts/gerar_legendas.py roteiro.txt --audio narracao.mp3 --saida legendas.srt

  Precisa do `ffmpeg`. Sem ele, ou sem áudio, use `--duracao 30`. Se o roteiro ou o áudio mudar, refaça. Os tempos são aproximados: peça para conferir no editor de vídeo.
- **Preferências:** ofereça guardar as escolhas para os próximos vídeos, e guarde só depois do sim.
