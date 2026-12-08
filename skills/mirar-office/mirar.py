# -*- coding: utf-8 -*-
"""Mirar Excel, CSV, Word y PowerPoint gastando pocos tokens, y renderizar a PNG para revisarlos.

Regla de uso: primero la forma (hojas, tamaño, encabezados), después solo lo que interesa
(columnas, filas que calzan con un patrón, una lámina). Nunca volcar una planilla entera.

    planilla  archivo.xlsx|.xlsm|.csv [--hoja H] [--filas 5] [--cols "regex"] [--buscar "regex"]
              [--max 40] [--out f.tsv]
              Sin --hoja: lista las hojas con su tamaño y muestra encabezados + 5 filas de cada una.
    word      archivo.docx [--buscar "regex"] [--parrafos 1-40] [--tablas] [--max 6000] [--out f.txt]
    pptx      archivo.pptx [--laminas 1-5] [--notas] [--max 6000] [--out f.txt]
    ver       archivo.pdf|.docx|.pptx|.xlsx|.html [--paginas 1-6] [--dpi 60] [--dir carpeta]
              [--hoja-contacto]   PNG por página, o todas en una sola imagen (más barato de mirar).
              Office se convierte a PDF con LibreOffice (soffice) o, en Windows, con Word/PowerPoint/Excel.
              HTML necesita Playwright (pip install playwright; python -m playwright install chromium).
"""
import argparse
import csv
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def rango(spec, total):
    """'1-3,7,10-' (base 1) -> índices base 0."""
    if not spec:
        return list(range(total))
    out = []
    for parte in spec.replace(" ", "").split(","):
        if "-" in parte:
            a, b = parte.split("-", 1)
            a, b = int(a) if a else 1, int(b) if b else total
        else:
            a = b = int(parte)
        out += [i - 1 for i in range(max(a, 1), min(b, total) + 1) if i - 1 not in out]
    return out


def emitir(texto, maximo, out):
    if out:
        Path(out).write_text(texto, encoding="utf-8")
        print(f"ok -> {out} ({len(texto)} caracteres)")
    elif maximo and len(texto) > maximo:
        print(texto[:maximo])
        print(f"\n[truncado: {maximo} de {len(texto)} caracteres; acote o use --out]")
    else:
        print(texto)


def celda(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).replace("\t", " ").replace("\n", " ")[:80]


# ---------- planillas ----------
def hojas(ruta):
    """{nombre: iterador de filas} sin cargar fórmulas (valores calculados)."""
    if ruta.suffix.lower() in (".csv", ".tsv", ".txt"):
        texto = ruta.read_text(encoding="utf-8-sig", errors="replace")
        try:
            dialecto = csv.Sniffer().sniff(texto[:5000], delimiters=",;\t|")
        except csv.Error:
            dialecto = csv.excel
        return {ruta.name: list(csv.reader(texto.splitlines(), dialecto))}
    import openpyxl
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    return {ws.title: ws for ws in wb.worksheets}


def filas_de(h):
    return h if isinstance(h, list) else h.iter_rows(values_only=True)


def cmd_planilla(a):
    ruta = Path(a.archivo)
    todas = hojas(ruta)
    if a.hoja and a.hoja not in todas:
        sys.exit(f"no existe la hoja {a.hoja!r}; hay: {', '.join(todas)}")
    nombres = [a.hoja] if a.hoja else list(todas)
    patron = re.compile(a.buscar, re.I) if a.buscar else None
    salida = []
    for n in nombres:
        h = todas[n]
        tam = f"{len(h)} filas" if isinstance(h, list) else f"{h.max_row} filas x {h.max_column} columnas"
        salida.append(f"== {n} ({tam}) ==")
        filas = filas_de(h)
        enc = None
        for fila in filas:  # primera fila no vacía = encabezados
            if any(v not in (None, "") for v in fila):
                enc = [celda(v) for v in fila]
                break
        if enc is None:
            salida.append("(vacía)")
            continue
        while enc and not enc[-1]:
            enc.pop()
        idx = [i for i, e in enumerate(enc) if not a.cols or re.search(a.cols, e, re.I)] or list(range(len(enc)))
        salida.append("\t".join(enc[i] for i in idx))
        tope = a.max if (patron or a.hoja) else a.filas
        mostradas = 0
        for fila in filas:
            valores = [celda(fila[i]) if i < len(fila) else "" for i in range(len(enc))]
            if not any(valores):
                continue
            if patron and not patron.search(" ".join(valores)):
                continue
            mostradas += 1
            if mostradas <= tope:
                salida.append("\t".join(valores[i] for i in idx))
        if mostradas > tope:
            salida.append(f"[... {mostradas - tope} filas más; use --buscar, --cols o --max]")
    emitir("\n".join(salida), 0 if a.out else 20000, a.out)


# ---------- Word y PowerPoint ----------
def cmd_word(a):
    import docx
    d = docx.Document(a.archivo)
    pars = [p for p in d.paragraphs if p.text.strip()]
    out = [f"{len(pars)} párrafos con texto, {len(d.tables)} tablas"]
    patron = re.compile(a.buscar, re.I) if a.buscar else None
    for i in rango(a.parrafos, len(pars)):
        p = pars[i]
        if patron and not patron.search(p.text):
            continue
        estilo = p.style.name if p.style is not None else ""
        marca = f"[{estilo}] " if estilo.lower().startswith(("heading", "título", "titulo", "title")) else ""
        out.append(f"{i + 1}: {marca}{p.text.strip()}")
    if a.tablas:
        for k, t in enumerate(d.tables, 1):
            out.append(f"== tabla {k} ({len(t.rows)} filas) ==")
            for r in t.rows:
                out.append("\t".join(c.text.strip().replace("\n", " ") for c in r.cells))
    emitir("\n".join(out), a.max, a.out)


def cmd_pptx(a):
    from pptx import Presentation
    prs = Presentation(a.archivo)
    laminas = list(prs.slides)
    out = [f"{len(laminas)} láminas"]
    for i in rango(a.laminas, len(laminas)):
        s = laminas[i]
        out.append(f"== lámina {i + 1} ==")
        for sh in s.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip():
                out.append(sh.text_frame.text.strip())
            elif getattr(sh, "has_table", False) and sh.has_table:
                for r in sh.table.rows:
                    out.append("\t".join(c.text.strip() for c in r.cells))
        if a.notas and s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip():
            out.append(f"[notas] {s.notes_slide.notes_text_frame.text.strip()}")
    emitir("\n".join(out), a.max, a.out)


# ---------- render ----------
def a_pdf(ruta, carpeta):
    """Convierte Office a PDF: LibreOffice si está; si no, Office por COM en Windows."""
    ext = ruta.suffix.lower()
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice and sys.platform == "win32":
        for c in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                  r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
            if os.path.exists(c):
                soffice = c
    destino = carpeta / (ruta.stem + ".pdf")
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(carpeta), str(ruta)],
                       capture_output=True, timeout=180)
        if destino.exists():
            return destino
    if sys.platform == "win32":
        import win32com.client  # pywin32
        r, d = str(ruta.resolve()), str(destino.resolve())
        if ext in (".doc", ".docx", ".rtf"):
            app = win32com.client.DispatchEx("Word.Application")
            doc = app.Documents.Open(r, ReadOnly=True)
            doc.SaveAs(d, FileFormat=17)
            doc.Close(False)
        elif ext in (".ppt", ".pptx"):
            app = win32com.client.DispatchEx("PowerPoint.Application")
            doc = app.Presentations.Open(r, ReadOnly=True, WithWindow=False)
            doc.SaveAs(d, 32)
            doc.Close()
        else:
            app = win32com.client.DispatchEx("Excel.Application")
            app.DisplayAlerts = False
            doc = app.Workbooks.Open(r, ReadOnly=True)
            doc.ExportAsFixedFormat(0, d)
            doc.Close(False)
        app.Quit()
        if destino.exists():
            return destino
    sys.exit("no se pudo convertir a PDF: instale LibreOffice (o, en Windows, Microsoft Office y pywin32)")


def html_a_pdf(ruta, carpeta):
    from playwright.sync_api import sync_playwright
    destino = carpeta / (ruta.stem + ".pdf")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(Path(ruta).resolve().as_uri() if Path(ruta).exists() else str(ruta))
        pg.pdf(path=str(destino), print_background=True)
        b.close()
    return destino


def cmd_ver(a):
    import fitz
    carpeta = Path(a.dir or tempfile.mkdtemp(prefix="ver_"))
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = Path(a.archivo)
    ext = ruta.suffix.lower()
    if ext in (".html", ".htm") or str(a.archivo).startswith("http"):
        pdf = html_a_pdf(ruta, carpeta)
    elif ext in (".pdf", ".epub", ".xps", ".png", ".jpg", ".jpeg"):
        pdf = ruta
    else:
        pdf = a_pdf(ruta, carpeta)
    d = fitz.open(pdf)
    idx = rango(a.paginas or "1-6", d.page_count)
    imgs = []
    for i in idx:
        f = carpeta / f"{ruta.stem}_p{i + 1}.png"
        d[i].get_pixmap(dpi=a.dpi).save(f)
        imgs.append(f)
    if a.hoja_contacto and len(imgs) > 1:
        from PIL import Image, ImageDraw
        abiertas = [Image.open(f) for f in imgs]
        ancho = max(im.width for im in abiertas)
        alto = max(im.height for im in abiertas)
        cols = min(4, math.ceil(math.sqrt(len(abiertas))))
        filas = math.ceil(len(abiertas) / cols)
        hoja = Image.new("RGB", (cols * (ancho + 10) + 10, filas * (alto + 30) + 10), "white")
        dib = ImageDraw.Draw(hoja)
        for k, im in enumerate(abiertas):
            x, y = 10 + (k % cols) * (ancho + 10), 10 + (k // cols) * (alto + 30)
            hoja.paste(im, (x, y + 20))
            dib.rectangle([x - 1, y + 19, x + im.width, y + 20 + im.height], outline="#999")
            dib.text((x, y + 4), f"p. {idx[k] + 1}", fill="black")
        f = carpeta / f"{ruta.stem}_hoja.png"
        hoja.save(f)
        for g in imgs:
            g.unlink()
        imgs = [f]
    print(f"{d.page_count} páginas en total")
    for f in imgs:
        print(f)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("planilla")
    p.add_argument("archivo")
    p.add_argument("--hoja")
    p.add_argument("--filas", type=int, default=5)
    p.add_argument("--cols")
    p.add_argument("--buscar")
    p.add_argument("--max", type=int, default=40)
    p.add_argument("--out")
    p.set_defaults(f=cmd_planilla)
    p = sub.add_parser("word")
    p.add_argument("archivo")
    p.add_argument("--buscar")
    p.add_argument("--parrafos")
    p.add_argument("--tablas", action="store_true")
    p.add_argument("--max", type=int, default=6000)
    p.add_argument("--out")
    p.set_defaults(f=cmd_word)
    p = sub.add_parser("pptx")
    p.add_argument("archivo")
    p.add_argument("--laminas")
    p.add_argument("--notas", action="store_true")
    p.add_argument("--max", type=int, default=6000)
    p.add_argument("--out")
    p.set_defaults(f=cmd_pptx)
    p = sub.add_parser("ver")
    p.add_argument("archivo")
    p.add_argument("--paginas")
    p.add_argument("--dpi", type=int, default=60)
    p.add_argument("--dir")
    p.add_argument("--hoja-contacto", action="store_true")
    p.set_defaults(f=cmd_ver)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
