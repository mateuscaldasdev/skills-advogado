---
name: replica-no-seu-modelo
description: Escreve a réplica (impugnação à contestação) em Word, respondendo a cada ponto da defesa no modelo do próprio escritório. Use sempre que o advogado entregar uma contestação ou pedir "faz a réplica", "impugna essa contestação", "responde a defesa" ou "manifestação sobre a contestação", mesmo sem citar a skill.
allowed-tools: Bash(uv run *ler.py*), Bash(uv run *gerar_docx.py*), PowerShell(uv run *ler.py*), PowerShell(uv run *gerar_docx.py*)
---

# Réplica no modelo do escritório

## 1. Reunir

- **Contestação**: obrigatória.
- **Prazo**: são 15 dias úteis da intimação. Se a data não estiver nos arquivos, pergunte.
- **Petição inicial**: peça se não vier. É dela que saem os fatos do cliente.
- **Modelo**: procure `~/.claude/advogado/modelo-replica.docx`. Se não existir, peça uma réplica antiga em `.docx` e copie para lá, para não pedir de novo. Sem modelo, siga com estrutura comum e avise.

Leia cada arquivo, inclusive o modelo, com:

```
uv run "${CLAUDE_SKILL_DIR}/scripts/ler.py" "<arquivo>"
```

O texto vai para a subpasta `.apoio`, com o número das páginas. Página escaneada vira imagem: abra e leia também.

## 2. Mapear e parar

Mostre uma tabela com tudo o que a contestação alega: preliminares, prejudiciais, mérito, documentos e pedidos.

| # | O que a defesa alega | Página | Como responder | Prova que temos |
|---|---|---|---|---|

Aponte também o que a defesa **não** contestou, porque fato não impugnado pode ser presumido verdadeiro.

Espere o ok do advogado antes de escrever. A estratégia é dele, e corrigir a tabela é mais rápido do que corrigir a peça.

## 3. Escrever

Escreva `replica.md` na ordem da tabela, com os títulos, o tratamento e o fecho do modelo. Do modelo vem o jeito de escrever; os fatos dele são de outro caso e não entram.

- Fato: só o que está nos autos, com a página ou o ID.
- Súmula, tema e decisão: abra a fonte antes de citar, pela skill `pesquisa-com-fonte`. O que você não abriu sai como `[CONFERIR: ...]`, mesmo que pareça certo, porque o advogado assina embaixo. Artigo de lei segue a mesma regra se você tiver qualquer dúvida do texto.
- Dado que falta (nome, OAB, data): `[PREENCHER: ...]`.

## 4. Entregar

```
uv run "${CLAUDE_SKILL_DIR}/scripts/gerar_docx.py" replica.md --modelo "<modelo.docx>"
```

Antes de entregar, confira se cada linha da tabela tem resposta na peça. No chat, informe onde está o arquivo e liste os `[CONFERIR]` e `[PREENCHER]`. É minuta: a revisão, o prazo e a assinatura são do advogado.
