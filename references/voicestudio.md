# Voice Studio: a opção sem assinatura

[Voice Studio](https://github.com/debpalash/VoiceStudio) é um programa de terceiros, de código aberto, que gera e clona vozes no próprio computador, sem precisar de conta. Tem português (Brasil e Portugal), inglês, espanhol, francês e italiano no modelo padrão.

Informações consultadas em 26/12/2026; confira se ainda valem.

## Instalação

A pessoa instala por conta própria, pela [página de versões](https://github.com/debpalash/VoiceStudio/releases) ou pelas instruções do repositório. Não execute instaladores nem scripts de instalação por ela sem um pedido claro.

- No Windows, o instalador da página de versões **não é assinado**, e o Windows mostra um alerta de segurança. Explique isso antes.
- O programa baixa modelos de voz pela internet. Eles podem ocupar bastante espaço.
- Com placa de vídeo é mais rápido. Há opção de rodar só no processador.

## Uso

Oriente a pessoa a usar a tela do programa: escolher ou criar a voz, colar o roteiro ajustado, gerar e ouvir.

Com o programa aberto, a skill também pode gerar o MP3 com `scripts/gerar_audio.py --ferramenta voicestudio`, pela API local na porta 3900. As vozes disponíveis aparecem em http://127.0.0.1:3900/elevenlabs/v1/voices.

## Configuração preferida

Em um teste de escuta em português, as preferidas foram estas, e o script já as usa:

- **Feminina** (`--genero female`, o padrão): voz descrita como feminina e jovem, 32 passos e semente 2.
- **Masculina** (`--genero male`): só o texto e a semente 2.

Foi a avaliação de uma pessoa com uma frase. Na masculina nada pede uma voz de homem, então com outro texto o timbre pode mudar: ouça antes de usar.

## Perfis StoryVoz (opcional)

Se o Voice Studio tiver perfis chamados **StoryVoz Feminina** ou **StoryVoz Masculina**, o script os usa no lugar da voz padrão, em português, para manter o timbre entre um texto e outro. Sem eles, vale a configuração preferida acima. Para ignorar os perfis, use `--sem-perfil`.

Para criar um, gere um áudio de que a pessoa goste e salve no programa como perfil de voz, com um desses nomes e o texto falado no áudio.

## Se a voz soar robótica ou errar palavras

1. **Informe o idioma** do roteiro em `--idioma`.
2. **Gere outras versões** com `--semente 1`, `2`, `3` e escolha de ouvido.
3. **Use uma voz de referência brasileira**, porque o modelo imita a referência. Grave de 10 a 20 segundos da própria voz (ou de quem autorizou), em lugar silencioso, falando como no vídeo. No programa, crie um perfil de voz com essa gravação e use o nome dele em `--voz`.
4. **Ajuste o texto:** frases curtas, pontuação nas pausas, siglas escritas como se falam.

Se nada resolver, diga que este modelo tem limite e compare com outra ferramenta.

## Licença: avise antes de gerar

A licença do programa (AGPL-3.0) **não vale para os modelos de voz**. Cada modelo tem a sua.

- O modelo padrão, OmniVoice, é **não comercial** (CC-BY-NC). Não serve para anúncio, divulgação de negócio ou vídeo monetizado.
- Para uso comercial, a pessoa precisa conferir a licença do modelo no Model Manager. O [inventário do projeto](https://github.com/debpalash/VoiceStudio/blob/main/docs/licensing/model-inventory.md) não marcava nenhum como liberado para uso comercial.
- Se o vídeo for comercial e não houver modelo com licença clara, não recomende o Voice Studio para ele. Diga isso e sugira um plano pago da ElevenLabs.
