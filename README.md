# Skills do advogado para o Claude

Quatro skills para o Claude Code, feitas para escritório de advocacia. Tudo o que elas produzem é rascunho: a revisão e a assinatura são do advogado.

| Skill | O que faz |
|---|---|
| `transcrever-reuniao` | Gravação da reunião com o cliente vira texto e resumo, no seu computador |
| `replica-no-seu-modelo` | Responde a contestação ponto a ponto, no modelo do escritório |
| `pesquisa-com-fonte` | Jurisprudência só com número do processo e link |
| `roteiro-de-conteudo` | Dúvida de cliente vira roteiro de vídeo curto, dentro das regras da OAB |

## Instalar as skills

O jeito mais simples: cole isto no Claude Code.

```
https://github.com/mateuscaldasdev/skills-advogado

Instale estas skills e os programas que elas usam, e confirme que a transcrever-reuniao funciona.
```

Ou como plugin, dentro do Claude Code:

```
/plugin marketplace add mateuscaldasdev/skills-advogado
/plugin install advogado
```

Ou pelo terminal (precisa do Node.js):

```
npx skills add mateuscaldasdev/skills-advogado --global --agent claude-code
```

Depois de instalar, feche e abra o Claude Code.

Sem Claude Code? Cole o texto de um SKILL.md no início da conversa e o Claude segue aquele passo a passo. A transcrição não funciona assim, porque precisa rodar no seu computador.

## Instalar o que elas usam

Só a `transcrever-reuniao` precisa de programas a mais (FFmpeg e Whisper).

**Windows** (PowerShell):
```
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
winget install Python.Python.3.12
pip install -U openai-whisper
```

**Mac** (Terminal, com Homebrew):
```
brew install node ffmpeg python
pip3 install -U openai-whisper
```

## Usar

No Claude Code, peça em português: "transcreve essa reunião", "faz a réplica dessa contestação", "pesquisa jurisprudência sobre...", "faz um roteiro sobre essa dúvida".
