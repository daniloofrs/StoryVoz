# Outra voz no Voice Studio

A pergunta do passo 4 do [SKILL.md](../SKILL.md) vem antes.

## 1. Descreva a voz

Pergunte como a pessoa imagina a voz e traduza para termos em inglês, separados por vírgula:

| O que a pessoa pede | Termo |
|---|---|
| mulher ou homem | `female`, `male` |
| jovem ou meia-idade | `young adult`, `middle-aged` |
| voz grave, média ou aguda | `low pitch`, `moderate pitch`, `high pitch` |

## 2. Gere opções curtas

Salve em `amostra.txt` duas ou três frases do roteiro, de 5 a 15 segundos de fala:

    python scripts/gerar_audio.py amostra.txt --ferramenta voicestudio --confirmar --descricao "male, middle-aged, low pitch" --variacoes 3 --saida opcao.mp3

Peça para a pessoa ouvir `opcao-1`, `opcao-2` e `opcao-3`. Se nenhuma agradar, mude a descrição ou acrescente `--semente 10`.

## 3. Narre com a escolhida

    python scripts/narrar_conferido.py roteiro.txt --confirmar --amostra opcao-2.mp3 --texto-amostra amostra.txt --saida narracao.mp3

A narração inteira imita a opção escolhida. Guarde os dois arquivos da amostra: servem para os próximos vídeos.

Se a pessoa já tiver um perfil de voz no programa, use `--voz "nome do perfil"` no lugar da amostra. Só aceite como amostra uma voz criada aqui, a da própria pessoa ou a de quem autorizou ([clonagem.md](clonagem.md)).
