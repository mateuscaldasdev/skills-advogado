# Instalação (instruções para o Claude Code)

Você está instalando 4 skills para um advogado que talvez nunca tenha usado um terminal. Explique cada passo em uma frase simples, sem jargão, e rode os comandos por ele.

O que vai para o computador: o `uv` (programa gratuito que roda os scripts), as 4 skills em `~/.claude/skills` e o modelo de transcrição, de cerca de 500 MB. Diga isso e peça o ok antes de começar.

## 1. Instalar

**Windows** (PowerShell):

```powershell
$env:Path = "$HOME\.local\bin;$env:Path"
if (!(Get-Command uv -ErrorAction SilentlyContinue)) { irm https://astral.sh/uv/install.ps1 | iex }
$d = "$env:TEMP\skills-advogado"
irm https://github.com/mateuscaldasdev/skills-advogado/archive/refs/heads/main.zip -OutFile "$d.zip"
Expand-Archive "$d.zip" $d -Force
uv run "$d\skills-advogado-main\instalar.py"
```

**Mac e Linux**:

```bash
export PATH="$HOME/.local/bin:$PATH"
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
curl -L https://github.com/mateuscaldasdev/skills-advogado/archive/refs/heads/main.tar.gz | tar xz -C /tmp
uv run /tmp/skills-advogado-main/instalar.py
```

O download pode levar alguns minutos: use um tempo limite de 10 minutos.

## 2. Conferir

A última linha precisa ser `TUDO PRONTO`. Se aparecer `FALHOU`, leia o erro, resolva e rode o `instalar.py` de novo. Ele pode ser repetido sem perder nada.

- `uv` bloqueado ou não encontrado no Windows: `winget install --id astral-sh.uv -e`.
- Erro de DLL na transcrição no Windows: `winget install --id Microsoft.VCRedist.2015+.x64 -e`.
- Rede do escritório bloqueando: tente em outra internet.

## 3. Entregar

Mostre os 4 `OK` e diga que já dá para usar nesta conversa, em português:

- "Transcreve a reunião que está em Downloads"
- "Faz a réplica desta contestação"
- "Pesquisa jurisprudência sobre dano moral por negativação indevida no STJ"
- "Faz um roteiro de vídeo sobre prazo para receber a rescisão"

Pergunte se ele quer guardar agora uma réplica antiga em `.docx` como modelo. Se sim, copie para `~/.claude/advogado/modelo-replica.docx`.
