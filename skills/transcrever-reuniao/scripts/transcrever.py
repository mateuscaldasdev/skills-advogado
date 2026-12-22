# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["faster-whisper==1.2.1", "av>=14,<19"]
# ///
import argparse
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
MODELOS = {"normal": "small", "alta": "large-v3-turbo"}


def carregar(qualidade):
    from faster_whisper import WhisperModel

    nome = MODELOS[qualidade]
    nucleos = max(4, (os.cpu_count() or 4) // 2)
    try:
        return WhisperModel(nome, device="cpu", compute_type="int8", cpu_threads=nucleos, local_files_only=True)
    except Exception:
        print("Baixando o programa de transcrição (só na primeira vez)...", flush=True)
        return WhisperModel(nome, device="cpu", compute_type="int8", cpu_threads=nucleos)


def minuto(s):
    h, r = divmod(int(s), 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("arquivo", nargs="?")
    a.add_argument("--qualidade", choices=MODELOS, default="normal")
    a.add_argument("--saida", help="arquivo .txt de saída")
    a.add_argument("--preparar", action="store_true", help="só baixa o que falta")
    o = a.parse_args()
    if o.preparar:
        carregar(o.qualidade)
        return print("PRONTO")
    if not o.arquivo:
        sys.exit("Informe o arquivo da gravação.")
    origem = Path(o.arquivo).expanduser()
    if not origem.is_file():
        sys.exit(f"Não achei o arquivo: {origem}")
    saida = Path(o.saida) if o.saida else origem.with_name(f"{origem.stem} - transcrição.txt")
    inicio = time.time()
    try:
        trechos, info = carregar(o.qualidade).transcribe(str(origem), language="pt", vad_filter=True, condition_on_previous_text=False)
    except Exception as e:
        sys.exit(f"Não consegui abrir a gravação ({e}). Confira se o arquivo toca normalmente.")
    print(f"Duração: {minuto(info.duration)}", flush=True)
    linhas, duvidas, avisado = [], 0, 0
    for t in trechos:
        duvida = t.avg_logprob < -0.8 or t.compression_ratio > 2.4
        duvidas += duvida
        linhas.append(f"[{minuto(t.start)}] {t.text.strip()}{' (conferir)' if duvida else ''}")
        if t.end - avisado >= 60:
            avisado = t.end
            print(f"... {minuto(t.end)} de {minuto(info.duration)}", flush=True)
    if not linhas:
        sys.exit("Não encontrei fala nesta gravação.")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"Trechos para conferir: {duvidas}\nTempo gasto: {minuto(time.time() - inicio)}\nTRANSCRIÇÃO: {saida}")


main()
