# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
import json
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
sys.stderr.reconfigure(encoding="utf-8")
CNJ = re.compile(r"(?<!\d)(\d{7})-?(\d{2})\.?(\d{4})\.?(\d)\.?(\d{2})\.?(\d{4})(?!\d)")
UFS = "ac al ap am ba ce dft es go ma mt ms mg pa pb pr pe pi rj rn rs ro rr sc se sp to".split()
PAUSA = Path(tempfile.gettempdir()) / "cnj-fora-do-ar.txt"
DEZ_MINUTOS = 600
MILITAR = {"13": "tjmmg", "21": "tjmrs", "26": "tjmsp"}


def tribunais(j, tr):
    n = int(tr)
    if j == "8" and 1 <= n <= 27:
        return ["tj" + UFS[n - 1], "stj"]
    if j == "5":
        return ([f"trt{n}"] if 1 <= n <= 24 else []) + ["tst"]
    if j == "4" and 1 <= n <= 6:
        return [f"trf{n}", "stj"]
    if j == "6" and 1 <= n <= 27:
        return ["tre-" + UFS[n - 1], "tse"]
    return {"3": ["stj"], "7": ["stm"], "9": [MILITAR[tr]] if tr in MILITAR else []}.get(j, [])


def chave():
    pagina = urllib.request.urlopen(urllib.request.Request("https://datajud-wiki.cnj.jus.br/api-publica/acesso/", headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8", "ignore")
    achado = re.search(r"APIKey\s+([A-Za-z0-9+/]{40,}={0,2})", re.sub(r"<[^>]+>", " ", pagina))
    if not achado:
        raise RuntimeError("chave pública não encontrada na página do CNJ")
    return achado[1]


def buscar(tribunal, numero, k):
    corpo = json.dumps({"query": {"match": {"numeroProcesso": numero}}, "size": 5}).encode()
    pedido = urllib.request.Request(f"https://api-publica.datajud.cnj.jus.br/api_publica_{tribunal}/_search", corpo, {"Authorization": f"APIKey {k}", "Content-Type": "application/json"})
    for tentativa in (1, 2):
        try:
            dados = json.load(urllib.request.urlopen(pedido, timeout=20))
            return [h["_source"] for h in dados["hits"]["hits"]]
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 2:
                raise
            time.sleep(6)


def queda_recente():
    if PAUSA.exists() and time.time() - PAUSA.stat().st_mtime < DEZ_MINUTOS:
        return PAUSA.read_text(encoding="utf-8")
    return ""


def data(v):
    d = re.sub(r"\D", "", str(v or ""))[:8]
    return f"{d[6:]}/{d[4:6]}/{d[:4]}" if len(d) == 8 else "sem data"


def nomes(assuntos):
    planos = [x for a in assuntos or [] for x in (a if isinstance(a, list) else [a])]
    return ", ".join(x.get("nome", "") for x in planos[:4])


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: conferir.py <número do processo> [outros], ou conferir.py <arquivo.md>")
    if sys.argv[1] == "--preparar":
        return print("PRONTO")
    texto = " ".join(Path(a).read_text(encoding="utf-8", errors="ignore") if Path(a).is_file() else a for a in sys.argv[1:])
    achados = list(dict.fromkeys(CNJ.findall(texto)))
    if not achados:
        sys.exit("Nenhum número no formato do CNJ (0000000-00.0000.0.00.0000). STF e REsp: confira pelo link oficial.")
    k, fora_do_ar = None, queda_recente()
    for seq, dv, ano, j, tr, vara in achados:
        numero = f"{seq}-{dv}.{ano}.{j}.{tr}.{vara}"
        print(f"\n{numero}")
        if 98 - int(f"{seq}{ano}{j}{tr}{vara}00") % 97 != int(dv):
            print("  NÚMERO INVÁLIDO: o dígito verificador não bate. Não existe processo com esse número.")
            continue
        onde, processos = tribunais(j, tr), []
        try:
            if fora_do_ar:
                raise RuntimeError(fora_do_ar)
            k = k or chave()
            for t in onde:
                processos = buscar(t, f"{seq}{dv}{ano}{j}{tr}{vara}", k)
                if processos:
                    break
        except (OSError, RuntimeError, ValueError) as e:
            if not fora_do_ar:
                fora_do_ar = str(e) or type(e).__name__
                PAUSA.write_text(fora_do_ar, encoding="utf-8")
            print(f"  NÚMERO VÁLIDO, SEM RESPOSTA DO CNJ ({fora_do_ar}). A base está fora do ar: siga pelo link oficial e não repita a consulta agora.")
            continue
        for p in processos:
            print(f"  EXISTE no {p.get('tribunal', '?')} ({p.get('grau', '?')})\n  Classe: {p.get('classe', {}).get('nome', '?')}\n  Assuntos: {nomes(p.get('assuntos'))}\n  Órgão: {p.get('orgaoJulgador', {}).get('nome', '?')}\n  Ajuizado em: {data(p.get('dataAjuizamento'))}")
        if not processos:
            print(f"  NÃO ACHEI na base do CNJ ({', '.join(onde) or 'tribunal sem consulta'}). Número válido; pode ser sigilo ou atraso. Confira pelo link oficial.")


main()
