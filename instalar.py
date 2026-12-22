# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
DESTINO = CLAUDE / "skills"
SKILLS = ["transcrever-reuniao", "replica-no-seu-modelo", "pesquisa-com-fonte", "roteiro-de-conteudo"]
UV = os.environ.get("UV") or shutil.which("uv") or str(Path.home() / ".local" / "bin" / "uv")


def rodar(script, *args):
    r = subprocess.run([UV, "run", "--quiet", str(DESTINO / script), *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def copiar():
    DESTINO.mkdir(parents=True, exist_ok=True)
    (CLAUDE / "advogado").mkdir(exist_ok=True)
    for nome in SKILLS:
        alvo = DESTINO / nome
        if alvo.exists():
            guarda = CLAUDE / "advogado" / "versoes-antigas" / time.strftime("%Y-%m-%d-%H%M%S")
            guarda.mkdir(parents=True, exist_ok=True)
            shutil.move(str(alvo), str(guarda / nome))
        shutil.copytree(AQUI / "skills" / nome, alvo, ignore=shutil.ignore_patterns("evals", "__pycache__"))


def testar():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ok, s = rodar("transcrever-reuniao/scripts/transcrever.py", AQUI / "exemplos" / "reuniao-exemplo.mp3", "--saida", tmp / "t.txt")
        ok = ok and "carteira de trabalho" in (tmp / "t.txt").read_text(encoding="utf-8").lower()
        yield "transcrever-reuniao", ok, s
        ok, s = rodar("replica-no-seu-modelo/scripts/ler.py", AQUI / "exemplos" / "contestacao-exemplo.pdf")
        if ok:
            (tmp / "r.md").write_text("# Réplica\n\nTexto de **teste**.", encoding="utf-8")
            ok, s = rodar("replica-no-seu-modelo/scripts/gerar_docx.py", tmp / "r.md", "--modelo", AQUI / "exemplos" / "modelo-replica-exemplo.docx")
        yield "replica-no-seu-modelo", ok and (tmp / "r.docx").exists(), s
        ok, s = rodar("pesquisa-com-fonte/scripts/conferir.py", "0000001-00.2020.8.26.0100")
        yield "pesquisa-com-fonte", ok and "INVÁLIDO" in s, s
        yield "roteiro-de-conteudo", (DESTINO / "roteiro-de-conteudo" / "SKILL.md").exists(), ""


def main():
    print("1/3 Copiando as skills...", flush=True)
    copiar()
    print("2/3 Baixando o que elas usam (cerca de 500 MB, só na primeira vez)...", flush=True)
    for s in ("transcrever-reuniao/scripts/transcrever.py", "transcrever-reuniao/scripts/gerar_docx.py", "replica-no-seu-modelo/scripts/ler.py"):
        ok, saida = rodar(s, "--preparar")
        if not ok:
            print(f"  problema em {s}:\n{saida}")
    print("3/3 Testando...", flush=True)
    tudo = True
    for nome, ok, saida in testar():
        tudo = tudo and ok
        print(f"  {'OK    ' if ok else 'FALHOU'} {nome}" + ("" if ok else f"\n{saida}"))
    print(f"\nPasta das skills: {DESTINO}")
    print("TUDO PRONTO" if tudo else "FALTOU ALGO: veja as linhas FALHOU")
    sys.exit(not tudo)


main()
