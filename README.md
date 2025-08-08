# Bot Discord Multifuncional

Este projeto é um bot para Discord com comandos de utilidade, música e gravação, podendo ser executado tanto em Node.js quanto em Python.

## Tecnologias Utilizadas

- **Node.js**
  - discord.js
  - @discordjs/voice
  - play-dl
  - ytdl-core / ytdl-core-discord
  - ffmpeg
- **Python**
  - discord.py
  - ffmpeg

## Funcionalidades

- Entrar em canal de voz
- Tocar músicas do YouTube
- Enviar mensagens automáticas
- Criar enquetes
- Informações do servidor
- Gravação de áudio (apenas protótipo Python)

## Comandos Principais

- `!venha_mochila` — Bot entra no canal de voz
- `!tocar <nome ou link>` — Toca música do YouTube
- `!info` — Mostra informações do servidor
- `!enquete <pergunta>` — Cria uma enquete
- `!mensagem` — Mensagem personalizada
- `!mensagem_motivacional` — Mensagem motivacional

## Estrutura do Projeto

```
├── index.js           # Bot principal Node.js
├── voice_recorder.py  # Protótipo de gravação Python
├── config.js / .py    # Configuração de token
├── gravacoes/         # Pasta para gravações
├── logs/              # Logs do bot
├── .gitignore         # Arquivos ignorados no Git
```

## Como Executar

### Node.js
1. Instale as dependências:
   ```bash
   npm install
   ```
2. Configure o token em `config.js`.
3. Execute:
   ```bash
   node index.js
   ```

### Python (apenas gravação)
1. Instale as dependências:
   ```bash
   pip install discord.py ffmpeg-python
   ```
2. Configure o token em `config.py`.
3. Execute:
   ```bash
   python bot.py
   ```

## Observações
- O bot de música depende do funcionamento das bibliotecas de streaming, que podem ser afetadas por mudanças no YouTube.
- A gravação de áudio via Discord é limitada pela API.

## Licença
MIT
