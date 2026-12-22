# /// script
# requires-python = ">=3.10"
# dependencies = ["python-docx>=1.1,<2"]
# ///
import argparse
import re
import sys
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as ALINHA
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
MARCAS = re.compile(r"(\*\*.+?\*\*|(?<!\*)\*[^*\n]+?\*(?!\*)|\[(?:CONFERIR|PREENCHER)[^\]]*\])")


def recuo_esquerdo(p):
    return p.paragraph_format.left_indent or 0


def aprender(doc):
    pars = [p for p in doc.paragraphs if p.text.strip() and p.runs]
    longos = [p for p in pars if len(p.text) > 120]
    citacoes = [p for p in longos if recuo_esquerdo(p) > Cm(2)]
    textos = [p for p in longos if p not in citacoes] or longos
    titulos = [p for p in pars if len(p.text) < 110 and (p.style.name.startswith(("Heading", "Título")) or all(r.bold or r.style.font.bold for r in p.runs if r.text.strip()))]
    corpo = titulos[1:] if len(titulos) > 2 else titulos
    meio = lambda lista: lista[len(lista) // 2] if lista else None
    return {"texto": meio(textos), "titulo": meio(corpo), "citacao": meio(citacoes)}


def limpar(doc):
    achou_texto = False
    for el in list(doc.element.body):
        if el.tag == qn("w:sectPr"):
            continue
        desenho = el.findall(".//" + qn("w:drawing")) or el.findall(".//" + qn("w:pict"))
        achou_texto = achou_texto or bool("".join(t.text or "" for t in el.iter(qn("w:t"))).strip())
        if desenho and not achou_texto:
            continue
        doc.element.body.remove(el)


def escrever(p, texto, base=None, negrito=False):
    for pedaco in filter(None, MARCAS.split(texto)):
        forte = pedaco.startswith("**") and pedaco.endswith("**") and len(pedaco) > 4
        leve = not forte and pedaco.startswith("*") and pedaco.endswith("*") and len(pedaco) > 2
        r = p.add_run(pedaco[2:-2] if forte else pedaco[1:-1] if leve else pedaco)
        if base is not None and base._r.rPr is not None:
            if r._r.rPr is not None:
                r._r.remove(r._r.rPr)
            r._r.insert(0, deepcopy(base._r.rPr))
        if forte or negrito:
            r.bold = True
        elif base is not None and not negrito:
            r.bold = None
        if leve:
            r.italic = True
        if re.match(r"\[(CONFERIR|PREENCHER)", pedaco):
            r.font.highlight_color = 7


def paragrafo(doc, texto, molde=None, negrito=False, alinhar=None):
    p = doc.add_paragraph()
    base = None
    if molde is not None:
        base = next((r for r in molde.runs if r.text.strip()), None)
        p.style = molde.style
        if molde._p.pPr is not None:
            if p._p.pPr is not None:
                p._p.remove(p._p.pPr)
            pPr = deepcopy(molde._p.pPr)
            for marca in ("w:numPr", "w:sectPr"):
                for el in pPr.findall(qn(marca)):
                    pPr.remove(el)
            p._p.insert(0, pPr)
    if alinhar is not None:
        p.alignment = alinhar
    escrever(p, texto, base, negrito)
    return p


def tabela(doc, linhas, molde):
    celulas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in linhas if not re.fullmatch(r"[\s|:\-]+", l)]
    t = doc.add_table(rows=0, cols=max(map(len, celulas)))
    if "Table Grid" in [s.name for s in doc.styles]:
        t.style = "Table Grid"
    base = next((r for r in molde.runs if r.text.strip()), None) if molde is not None else None
    for i, linha in enumerate(celulas):
        for celula, texto in zip(t.add_row().cells, linha):
            escrever(celula.paragraphs[0], texto, base, negrito=i == 0)
            celula.paragraphs[0].paragraph_format.space_after = Pt(2)
    doc.add_paragraph()


def documento_padrao():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.top_margin = Cm(3)
    s.right_margin = s.bottom_margin = Cm(2)
    n = doc.styles["Normal"]
    n.font.name, n.font.size = "Arial", Pt(12)
    n.paragraph_format.space_after, n.paragraph_format.line_spacing = Pt(8), 1.3
    return doc


def main():
    a = argparse.ArgumentParser()
    a.add_argument("texto", nargs="?")
    a.add_argument("saida", nargs="?")
    a.add_argument("--modelo")
    a.add_argument("--preparar", action="store_true")
    o = a.parse_args()
    if o.preparar:
        return print("PRONTO")
    if not o.texto or not Path(o.texto).is_file():
        sys.exit(f"Não achei o texto: {o.texto}")
    if o.modelo and Path(o.modelo).suffix.lower() != ".docx":
        sys.exit("O modelo precisa ser .docx. Abra no Word e salve nesse formato.")
    if o.modelo:
        doc = Document(str(Path(o.modelo).expanduser()))
        molde = aprender(doc)
        limpar(doc)
    else:
        doc, molde = documento_padrao(), {"texto": None, "titulo": None, "citacao": None}

    linhas = Path(o.texto).read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(linhas):
        l = linhas[i].strip()
        i += 1
        if not l or re.fullmatch(r"-{3,}", l):
            continue
        if l.startswith("|"):
            bloco = [l]
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                bloco.append(linhas[i])
                i += 1
            tabela(doc, bloco, molde["texto"])
        elif m := re.match(r"(#+)\s+(.*)", l):
            p = paragrafo(doc, m[2].replace("**", ""), molde["titulo"], negrito=True)
            p.paragraph_format.keep_with_next = True
            if molde["titulo"] is None:
                p.paragraph_format.space_before = Pt(12)
                for r in p.runs:
                    r.font.size = Pt({1: 16, 2: 13}.get(len(m[1]), 12))
        elif l.startswith(">"):
            p = paragrafo(doc, l.lstrip("> "), molde["citacao"] or molde["texto"])
            if molde["citacao"] is None:
                p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(4), Cm(0)
        elif m := re.match(r"[-*]\s+(.*)", l):
            p = paragrafo(doc, "•  " + m[1], molde["texto"])
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1), Cm(-0.5)
        else:
            paragrafo(doc, l, molde["texto"], alinhar=None if molde["texto"] is not None else ALINHA.LEFT)
    saida = Path(o.saida) if o.saida else Path(o.texto).with_suffix(".docx")
    try:
        doc.save(str(saida))
    except PermissionError:
        sys.exit(f"Feche o arquivo no Word e rode de novo: {saida}")
    print(f"WORD: {saida.resolve()}")


main()
