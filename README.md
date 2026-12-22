# 4 skills de advogado para o Claude Code

| Skill | Você entrega | Ela devolve |
|---|---|---|
| **transcrever-reuniao** | a gravação da reunião | transcrição com minutos e resumo em Word |
| **replica-no-seu-modelo** | a contestação | réplica em Word, ponto a ponto, no modelo do seu escritório |
| **pesquisa-com-fonte** | o tema | decisões a favor e contra, com número e link (e conferência na base do CNJ, quando ela responde) |
| **roteiro-de-conteudo** | a dúvida que o cliente repete | roteiro de vídeo e legenda dentro das regras da OAB |

Tudo o que sai é rascunho. A revisão e a assinatura são do advogado.

## Instalar

Abra o Claude Code no computador e cole:

```
Instale as skills de https://github.com/mateuscaldasdev/skills-advogado seguindo o arquivo INSTALAR.md do repositório. Explique cada passo em português simples, peça a minha autorização antes de instalar e, no fim, me mostre o teste de cada skill.
```

Ele instala, testa e avisa quando estiver pronto. Funciona no Windows e no Mac.

## Usar

Peça em português, com o arquivo na conversa ou dizendo a pasta:

- "Transcreve a reunião que está em Downloads"
- "Faz a réplica desta contestação"
- "Pesquisa jurisprudência sobre dano moral por negativação indevida no STJ"
- "Faz um roteiro de vídeo sobre prazo para receber a rescisão"

Para testar sem documento de cliente, use a pasta `exemplos`. Os casos dela são inventados.

## Dados do cliente

O áudio é transcrito no seu computador e não sai dele. Os textos que você abre no Claude (transcrição, contestação, petição) são enviados à Anthropic para serem lidos, como em qualquer conversa com o Claude.

Feito por [Mateus Caldas](https://www.instagram.com/maateuscaldas).
