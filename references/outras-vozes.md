# Outras narrações no Voice Studio

Para mudar a voz, use `--descricao` com termos em inglês separados por vírgula:

| O que a pessoa pede | Termo |
|---|---|
| mulher ou homem | `female`, `male` |
| jovem ou meia-idade | `young adult`, `middle-aged` |
| voz grave, média ou aguda | `low pitch`, `moderate pitch`, `high pitch` |

Exemplo:

    python scripts/gerar_audio.py roteiro.txt --ferramenta voicestudio --descricao "male, middle-aged, low pitch" --variacoes 3 --saida narracao.mp3

- Gere 3 versões e peça para a pessoa ouvir. Se nenhuma agradar, mude a descrição ou a `--semente`.
- Se ela tiver um perfil de voz no programa, use `--voz "nome do perfil"`.
- Vozes descritas não passaram pelo teste de escuta das padrão: avise que o resultado varia.
- Valem o aviso de licença e as regras de clonagem.
