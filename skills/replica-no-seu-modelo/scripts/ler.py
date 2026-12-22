# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdfium2>=4.30,<6", "pillow>=10", "python-docx>=1.1,<2"]
# ///
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def ler_pdf(origem, pasta):
    import pypdfium2 as pdfium

    try:
        pdf = pdfium.PdfDocument(str(origem))
    except pdfium.PdfiumError as e:
        sys.exit(f"Não consegui abrir o PDF ({e}). Se ele tem senha, salve uma cópia sem senha.")
    partes, imagens = [], []
    for n in range(len(pdf)):
        pagina = pdf[n]
        texto = pagina.get_textpage().get_text_bounded().replace("\r", "").strip()
        if len(texto) < 40:
            img = pasta / f"{origem.stem}-pagina-{n + 1:03d}.png"
            pagina.render(scale=2).to_pil().save(img)
            imagens.append(img)
            texto = f"{texto}\n[página escaneada: leia a imagem {img}]".strip()
        partes.append(f"===== página {n + 1} =====\n{texto}")
    return "\n\n".join(partes), len(pdf), imagens


def ler_docx(origem):
    from docx import Document
    from docx.table import Table

    partes = []
    for bloco in Document(str(origem)).iter_inner_content():
        if isinstance(bloco, Table):
            partes += [" | ".join(c.text.strip() for c in linha.cells) for linha in bloco.rows]
        elif bloco.text.strip():
            partes.append(bloco.text)
    return "\n".join(partes)


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: ler.py <arquivo.pdf ou .docx>")
    if sys.argv[1] == "--preparar":
        import docx, PIL, pypdfium2  # noqa: F401, E401
        return print("PRONTO")
    origem = Path(sys.argv[1]).expanduser()
    if not origem.is_file():
        sys.exit(f"Não achei o arquivo: {origem}")
    pasta = origem.resolve().parent / ".apoio"
    try:
        pasta.mkdir(exist_ok=True)
    except OSError:
        pasta = Path(tempfile.mkdtemp(prefix="apoio-"))
    tipo = origem.suffix.lower()
    if tipo == ".pdf":
        texto, paginas, imagens = ler_pdf(origem, pasta)
        print(f"Páginas: {paginas}")
        if imagens:
            print(f"Páginas escaneadas, leia as imagens: {len(imagens)}")
            print("\n".join(str(i) for i in imagens))
    elif tipo == ".docx":
        texto = ler_docx(origem)
    elif tipo in (".txt", ".md"):
        texto = origem.read_text(encoding="utf-8", errors="replace")
    else:
        sys.exit("Leio PDF, DOCX e TXT. Arquivo .doc antigo: abra no Word e salve como .docx.")
    saida = pasta / f"{origem.stem}.txt"
    saida.write_text(texto, encoding="utf-8")
    print(f"TEXTO: {saida}")


main()
