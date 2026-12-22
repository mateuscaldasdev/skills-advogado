---
name: pesquisa-com-fonte
description: Pesquisa jurisprudência, súmula e lei e só entrega decisão com número e link, separando o que ajuda e o que atrapalha a tese. Use sempre que o advogado pedir "jurisprudência sobre", "acha decisão", "tem súmula", "o que o TJ, STJ ou TST entende" ou quiser conferir se uma decisão citada existe, mesmo sem citar a skill.
allowed-tools: WebSearch, WebFetch, Bash(uv run *conferir.py*), PowerShell(uv run *conferir.py*)
---

# Pesquisa com fonte

Decisão inventada em petição já rendeu multa a advogado. Por isso, aqui nada vem da memória: cada item foi aberto na internet nesta conversa.

## 1. Recortar

Precisa de tema, tribunal e lado (autor ou réu). Se faltar algo que mude a busca, faça uma pergunta só. Sem resposta, assuma e diga o que assumiu.

## 2. Buscar

Comece por súmula, tema repetitivo e repercussão geral, que pesam mais. Depois acórdãos recentes. Prefira os sites dos tribunais e o planalto.gov.br. JusBrasil e similares servem para achar, e o link final deve ser o oficial quando ele abrir.

Abra cada página e leia a ementa. Trecho do resultado de busca não basta.

Pare com 3 decisões a favor e 2 contra, ou depois de abrir umas 10 páginas, e entregue. O advogado está esperando e pode pedir mais. PDF de tribunal que não abre de primeira: siga para outra decisão.

## 3. Conferir os números

```
uv run "${CLAUDE_SKILL_DIR}/scripts/conferir.py" <número do processo> [outros números]
```

Rode uma vez só, no fim, com todos os números juntos. O script valida o número e procura o processo na base pública do CNJ (DataJud). Isso prova que o processo existe. O que ele decidiu, só a ementa prova.

- `EXISTE`: compare tribunal, classe e assunto com a decisão.
- `NÃO ACHEI`: pode ser sigilo ou atraso da base. Entregue só se o link oficial abrir, e avise.
- `SEM RESPOSTA DO CNJ`: a base saiu do ar. Vale a ementa lida, sem o selo do CNJ. Não repita a consulta, entregue.
- `NÚMERO INVÁLIDO`: não entregue.

STF e números como "REsp 1.234.567" não passam pelo script: valem pelo link oficial.

## 4. Entregar

**Resposta curta**: em até 3 linhas, como os tribunais têm decidido e o quanto isso é firme.

Depois, duas tabelas, **A favor** e **Contra**. O outro lado vai usar a segunda, então ela não pode faltar.

| Decisão (tribunal, número, data) | O que decidiu | Trecho da ementa | Conferência | Link |
|---|---|---|---|---|

Em "Conferência", escreva `ementa lida + CNJ`, `ementa lida` ou `só resumo, abrir antes de usar`.

Não achou? Escreva "não encontrei" e diga onde procurou. Três decisões conferidas valem mais do que dez duvidosas.
