# Clonar a própria voz no Voice Studio

Antes de tudo, siga [clonagem.md](clonagem.md): confirme que a voz é da pessoa ou que o dono autorizou. Avise que o modelo padrão é **não comercial**, mesmo com a própria voz.

## 1. Ensine a gravar

- No Windows, abra o **Gravador de Som**. No celular, use o gravador e passe o arquivo para o computador.
- Lugar silencioso, sem música, microfone a um palmo da boca.
- Falar no mesmo tom que quer nos vídeos, de 10 a 20 segundos.

Peça para a pessoa ler exatamente este texto:

> Oi, esta é a minha voz de verdade. Gosto de falar com calma e clareza. Hoje quero contar uma novidade: preparei um roteiro curto para o meu vídeo. Repare no ritmo, respire fundo e vamos gravar. Que bom ter você aqui até o final!

Peça o caminho do arquivo gravado.

## 2. Crie o perfil

Com o Voice Studio aberto:

    python scripts/clonar_voz.py "CAMINHO_DA_GRAVACAO" --nome "Minha Voz" --autorizado

Só use `--autorizado` depois que a pessoa confirmar. Se ela falou outro texto, informe em `--texto` exatamente o que foi dito.

**Se o script falhar**, ensine a criar pelo programa: criar um perfil de voz, enviar a gravação, informar o texto falado, escolher o idioma e salvar como `Minha Voz`.

## 3. Gere com a voz clonada

    python scripts/gerar_audio.py roteiro.txt --ferramenta voicestudio --voz "Minha Voz" --variacoes 3 --saida narracao.mp3

A pessoa ouve e escolhe. Se soar estranho, grave de novo em um lugar mais silencioso.

A gravação e os áudios ficam no computador da pessoa. Não os coloque em repositórios.
