---
name: transcrever-reuniao
description: Transforma a gravação de uma reunião, atendimento ou audiência (áudio, vídeo ou áudio de WhatsApp) em transcrição com minutos e num resumo em Word. Use sempre que o advogado entregar uma gravação ou pedir "transcreve", "resume essa reunião", "o que o cliente falou" ou "o que ficou combinado", mesmo sem citar a skill.
allowed-tools: Bash(uv run *transcrever.py*), Bash(uv run *gerar_docx.py*), PowerShell(uv run *transcrever.py*), PowerShell(uv run *gerar_docx.py*)
---

# Transcrever reunião

A gravação tem segredo profissional. O script transcreve no próprio computador e o áudio não sai dele. O texto transcrito, sim, é lido por você para fazer o resumo.

## 1. Transcrever

```
uv run "${CLAUDE_SKILL_DIR}/scripts/transcrever.py" "<gravação>"
```

Gravação com mais de 5 minutos: rode em segundo plano e avise o advogado que pode demorar. Se o áudio for ruim ou o texto sair confuso, repita com `--qualidade alta` (mais lento).

A transcrição fica ao lado da gravação, com o minuto de cada fala. Trecho que o programa ouviu mal vem marcado com `(conferir)`.

## 2. Resumir

Leia a transcrição inteira e escreva `<nome> - resumo.md` com estas seções, pulando as que ficarem vazias:

- **Em uma frase**: quem é o cliente e o que ele quer
- **Fatos**, em ordem de data
- **Valores e datas**
- **Documentos**: os que ele tem e os que faltam
- **O que ficou combinado**: quem faz o quê e até quando
- **Perguntar ao cliente**: lacunas e contradições que mudam o caso

Ponha o minuto ao lado de cada fato, como `(12:40)`, para o advogado achar o trecho no áudio. Nome, valor ou data que caiu num trecho duvidoso leva `(conferir no áudio)`.

## 3. Entregar

```
uv run "${CLAUDE_SKILL_DIR}/scripts/gerar_docx.py" "<nome> - resumo.md"
```

Diga onde estão os dois arquivos e liste no chat só o que precisa ser conferido.

O resumo traz apenas o que foi dito. Análise jurídica só se o advogado pedir.
