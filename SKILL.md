---
name: storyvoz
description: Ajuda a escolher a melhor narração com voz de IA (ElevenLabs ou Voice Studio) para um vídeo, ou a clonar a própria voz. Use quando a pessoa pedir voz, narrador, narração ou clonagem da própria voz para Reels, Shorts, TikTok, YouTube ou outro vídeo.
---

# StoryVoz

Converse em português do Brasil, em linguagem simples, a não ser que a pessoa escreva em outro idioma. O roteiro ajustado fica no idioma da narração.

## 1. Entenda o vídeo

Pergunte apenas o que a pessoa ainda não contou:

1. **Roteiro ou tema:** o texto pronto, ou o assunto do vídeo.
2. **Plataforma:** Reels, Shorts, TikTok ou YouTube longo.
3. **Público:** para quem é o vídeo.
4. **Tom:** por exemplo, animado, calmo, sério ou divertido.
5. **Idioma da narração:** português, inglês, espanhol, francês ou italiano. Se não for dito, use o do roteiro.
6. **Voz:** preferência de voz feminina, masculina ou tanto faz.
7. **Uso:** é comercial (vende, divulga ou monetiza)?

## Limites

- Você não ouve o áudio. Escolha pelas informações de cada voz e peça para a pessoa ouvir as amostras.
- Não ajude a imitar ou clonar a voz de uma pessoa real sem autorização.

## 2. Estime a duração

Se houver roteiro, salve em um arquivo na pasta temporária do sistema, nunca dentro da pasta da skill. Rode a partir da pasta desta skill, trocando `roteiro.txt` pelo caminho completo do arquivo:

    python scripts/estimar_duracao.py roteiro.txt --ritmo normal

Os ritmos são `lento`, `normal` e `rapido`. O resultado é uma estimativa, calculada da mesma forma para todos os idiomas. Fora do português, avise que a margem de erro pode ser maior.

Se a pessoa disser quanto tempo o vídeo deve ter, acrescente `--meta 30` (em segundos) e ajuste o roteiro conforme o resultado. Depois, rode de novo no texto ajustado para confirmar a duração.

## 3. Defina o estilo

Consulte [references/plataformas.md](references/plataformas.md) para escolher o ritmo e o tipo de voz.

## 4. Ajuste o roteiro

Ofereça uma versão adaptada para fala, seguindo [references/roteiro.md](references/roteiro.md).

## Legendas (se a pessoa quiser)

    python scripts/gerar_legendas.py roteiro.txt --duracao 15 --saida legendas.srt

Use o roteiro ajustado. Se já houver o áudio, troque `--duracao` por `--audio narracao.mp3`, que acerta os tempos pelas pausas (precisa do ffmpeg). Se o roteiro mudar ou outra versão do áudio for escolhida, gere as legendas de novo. Avise que os tempos são aproximados e devem ser conferidos no editor. Salve na pasta que a pessoa escolher.

## 5. Escolha a ferramenta

Indique primeiro a **ElevenLabs** e pergunte se a pessoa tem assinatura paga.

- **Tem assinatura:** siga os passos 6 e 7.
- **Não tem:** ofereça o **Voice Studio**, seguindo [references/voicestudio.md](references/voicestudio.md). Confira o aviso de licença antes, principalmente se o uso for comercial.
- **Quer clonar a própria voz:** siga também [references/clonagem.md](references/clonagem.md).

**Sem assinatura e com uso comercial:** não deixe a pessoa sem saída. Explique que o modelo padrão do Voice Studio não serve e apresente as opções:

1. Assinar um plano pago da ElevenLabs, depois de conferir os termos.
2. Usar no Voice Studio um modelo cuja licença permita uso comercial, conferida pela própria pessoa.
3. Gravar a narração com a própria voz, sem IA.

Entregue o roteiro ajustado em qualquer caso.

Se a pessoa já disser qual ferramenta quer, respeite a escolha.

## 6. Busque as vozes

    python scripts/buscar_vozes.py --idioma pt --genero female

Use `pt`, `en`, `es`, `fr` ou `it` em `--idioma`. Para um sotaque específico, acrescente `--local`, como `en-US` ou `es-MX`.

A chave vem da variável de ambiente `ELEVENLABS_API_KEY`. Nunca peça que a pessoa cole a chave na conversa.

Se a busca não trouxer nada, repita sem filtro de local (`--local ""`). Se não houver chave ou a busca falhar, indique a [biblioteca de vozes](https://elevenlabs.io/app/voice-library) com os filtros a usar. Não invente vozes.

## Página comparativa (se a pessoa quiser ouvir lado a lado)

Salve a busca com `--saida vozes.json`, deixe no arquivo só as vozes que você vai recomendar e rode:

    python scripts/pagina_comparativa.py vozes.json --saida vozes.html

Salve os dois arquivos fora da pasta da skill.

## Gere o áudio (só se a pessoa pedir)

Na ElevenLabs, que gasta créditos:

    python scripts/gerar_audio.py roteiro.txt --voz VOICE_ID --saida narracao.mp3

Sem `--confirmar` o script só mostra o tamanho do texto. Mostre isso à pessoa e só acrescente `--confirmar` depois que ela concordar.

No Voice Studio, com o programa aberto:

    python scripts/gerar_audio.py roteiro.txt --ferramenta voicestudio --saida narracao.mp3

Informe o idioma com `--idioma` e use `--variacoes 3`: peça para a pessoa ouvir e escolher a que soar mais natural, começando pela primeira. Para voz masculina, use `--genero male`. Perfis chamados StoryVoz Feminina ou Masculina no Voice Studio são usados automaticamente. Se ela escolher uma, siga com essa. Sem `--voz`, ele usa a voz padrão, que pode soar artificial. Se a pessoa reclamar, siga a parte sobre voz robótica em [references/voicestudio.md](references/voicestudio.md). Antes de gerar, valem o aviso de licença e as regras de clonagem.

## Escolha da narração no Voice Studio

Antes de gerar, pergunte qual a pessoa prefere:

1. **Narração padrão feminina** (`--genero female`).
2. **Narração padrão masculina** (`--genero male`).
3. **Outra narração:** pergunte como ela imagina a voz e siga [references/outras-vozes.md](references/outras-vozes.md).

4. **A minha própria voz:** siga [references/clonar-minha-voz.md](references/clonar-minha-voz.md). Faça o passo a passo com a pessoa e, com o perfil criado, gere a narração.

Se ela já tiver dito qual quer, não pergunte de novo. Depois de ouvir, ela pode pedir outras a qualquer momento.

## Palavras faladas errado

Se a pessoa disser que uma palavra, nome ou sigla saiu errado, ensine a pronúncia seguindo [references/pronuncia.md](references/pronuncia.md) e gere de novo.

## Confira antes de entregar

No Voice Studio, entregue a narração com `scripts/narrar_conferido.py`, que grava cada frase pelo menos 3 vezes e escolhe a que passar na conferência. Siga [references/conferencia.md](references/conferencia.md). Use `gerar_audio.py` só para amostras rápidas de voz. Se faltar o transcritor, avise que a narração sairá sem conferência.

## 7. Recomende

Siga o formato de [references/recomendacao.md](references/recomendacao.md).
