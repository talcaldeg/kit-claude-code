# -*- coding: utf-8 -*-
"""Leer, editar y crear PDF y EPUB gastando pocos tokens.

Regla de uso: primero ubicar (info, indice, buscar), después leer solo el tramo
(texto --paginas / --cap). Nunca volcar un libro entero al chat: --out a un archivo temporal.

LEER (PDF y EPUB; en EPUB la unidad es el capítulo del spine, "cap")
    info      archivo                      páginas/capítulos, metadatos, ¿escaneado?, formularios
    indice    archivo                      tabla de contenidos con página o capítulo
    buscar    archivo "patron" [-C 80] [--max 30] [--regex] [--mayus]
    texto     archivo [--paginas 3-5,9] [--cap 2-4] [--max 6000] [--out f.txt]
    tablas    pdf --paginas 4              tablas como TSV (pdfplumber)
    ocr       pdf [--paginas 1-3] [--buscable salida.pdf]   Tesseract en español
    ver       archivo [--paginas 1,5] [--dpi 70] [--dir carpeta]   PNG para mirar con Read
    campos    pdf                          campos de formulario y su valor

EDITAR (siempre a un archivo de salida; si es el mismo, se reemplaza al final)
    unir      salida.pdf a.pdf b.pdf ...
    extraer   pdf salida.pdf --paginas 1-3,7
    borrar    pdf salida.pdf --paginas 2,4
    rotar     pdf salida.pdf --paginas 1 --grados 90
    comprimir pdf salida.pdf [--dpi 150]
    llenar    pdf salida.pdf campo=valor ...
    meta      archivo salida [--titulo T] [--autor A] [--idioma es] [--asunto S] [--editorial E]
    reemplazar archivo salida "viejo" ["nuevo"] [--regex] [--simular]
              PDF: censura real del texto y, si hay "nuevo", lo escribe encima (Helvetica).
              EPUB: solo en el texto, nunca dentro de etiquetas; no cruza <em>/<span>.
    desarmar  epub carpeta                 para editar a mano con Grep/Edit
    armar     carpeta salida.epub          mimetype primero y sin comprimir
    validar   epub                         estructura, manifest, spine y XHTML bien formado

CREAR
    crear     salida.epub fuente.md|.txt|carpeta ... --titulo T [--autor A] [--idioma es] [--portada img]
              Markdown simple: cada "# Título" abre capítulo; ##, ###, **negrita**, *cursiva*,
              > cita, listas con "- " o "1. ", "---" separador. Una carpeta toma sus .md/.txt en orden.
"""
import argparse
import os
import posixpath
import re
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import unquote

import fitz  # pymupdf
from lxml import etree, html as lhtml

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

NS = {"opf": "http://www.idpf.org/2007/opf", "dc": "http://purl.org/dc/elements/1.1/",
      "c": "urn:oasis:names:tc:opendocument:xmlns:container",
      "ncx": "http://www.daisy.org/z3986/2005/ncx/", "x": "http://www.w3.org/1999/xhtml",
      "epub": "http://www.idpf.org/2007/ops"}
BLOQUES = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "tr", "blockquote",
           "section", "article", "pre", "figcaption", "dt", "dd", "table", "hr"}


# ---------- utilidades ----------
def es_epub(p):
    return str(p).lower().endswith(".epub")


def rango(spec, total):
    """'1-3,7,10-' (base 1) -> índices base 0, en orden y sin repetir."""
    if not spec:
        return list(range(total))
    out = []
    for parte in spec.replace(" ", "").split(","):
        if "-" in parte:
            a, b = parte.split("-", 1)
            a = int(a) if a else 1
            b = int(b) if b and b != "fin" else total
        else:
            a = b = int(parte)
        for i in range(max(a, 1), min(b, total) + 1):
            if i - 1 not in out:
                out.append(i - 1)
    return out


def limpio(t):
    lineas = [re.sub(r"[ \t ]+", " ", l).strip() for l in t.splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lineas)).strip()


def guardar_pdf(doc, salida, origen=None):
    salida = Path(salida)
    if origen and Path(origen).resolve() == salida.resolve():
        tmp = salida.with_suffix(".tmp.pdf")
        doc.save(tmp, garbage=3, deflate=True)
        doc.close()
        os.replace(tmp, salida)
    else:
        doc.save(salida, garbage=3, deflate=True)
    print(f"ok -> {salida} ({salida.stat().st_size // 1024} KB)")


def emitir(texto, maximo, out):
    if out:
        Path(out).write_text(texto, encoding="utf-8")
        print(f"ok -> {out} ({len(texto)} caracteres)")
    elif maximo and len(texto) > maximo:
        print(texto[:maximo])
        print(f"\n[truncado: {maximo} de {len(texto)} caracteres; acote --paginas/--cap o use --out]")
    else:
        print(texto)


# ---------- EPUB: lectura de la estructura ----------
class Epub:
    def __init__(self, ruta):
        self.ruta = ruta
        self.z = zipfile.ZipFile(ruta)
        cont = etree.fromstring(self.z.read("META-INF/container.xml"))
        self.opf_path = cont.find(".//c:rootfile", NS).get("full-path")
        self.opf = etree.fromstring(self.z.read(self.opf_path))
        self.base = posixpath.dirname(self.opf_path)
        self.manifest = {}
        for it in self.opf.iterfind(".//opf:manifest/opf:item", NS):
            self.manifest[it.get("id")] = (self.abs(it.get("href")), it.get("media-type", ""),
                                           it.get("properties", ""))
        self.spine = [self.manifest[i.get("idref")][0]
                      for i in self.opf.iterfind(".//opf:spine/opf:itemref", NS)
                      if i.get("idref") in self.manifest]

    def abs(self, href, desde=None):
        base = posixpath.dirname(desde) if desde else self.base
        return posixpath.normpath(posixpath.join(base, unquote(href.split("#")[0])))

    def texto(self, nombre):
        doc = lhtml.fromstring(self.z.read(nombre))
        for el in doc.xpath("//script|//style|//head"):
            el.drop_tree()
        for el in doc.iter():
            tag = el.tag if isinstance(el.tag, str) else ""
            if tag == "br":
                el.tail = "\n" + (el.tail or "")
            elif tag in BLOQUES:
                el.tail = "\n" + (el.tail or "")
        return limpio(doc.text_content())

    def meta(self):
        md = self.opf.find(".//opf:metadata", NS)
        out = {}
        for el in md:
            if isinstance(el.tag, str) and el.tag.startswith("{%s}" % NS["dc"]) and (el.text or "").strip():
                out.setdefault(etree.QName(el).localname, []).append(el.text.strip())
        return out

    def indice(self):
        """[(nivel, titulo, cap base 1 o None)] desde nav (EPUB 3) o NCX (EPUB 2)."""
        cap = {n: i + 1 for i, n in enumerate(self.spine)}
        for href, media, props in self.manifest.values():
            if "nav" in props.split():
                doc = etree.fromstring(self.z.read(href), etree.XMLParser(recover=True))
                navs = [n for n in doc.iter("{%s}nav" % NS["x"])
                        if n.get("{%s}type" % NS["epub"]) == "toc"] or list(doc.iter("{%s}nav" % NS["x"]))
                if navs:
                    out = []
                    for a in navs[0].iter("{%s}a" % NS["x"]):
                        nivel = sum(1 for x in a.iterancestors("{%s}ol" % NS["x"]))
                        out.append((nivel, limpio("".join(a.itertext())), cap.get(self.abs(a.get("href", ""), href))))
                    return out
        for href, media, _ in self.manifest.values():
            if media == "application/x-dtbncx+xml":
                doc = etree.fromstring(self.z.read(href))
                out = []
                for np in doc.iter("{%s}navPoint" % NS["ncx"]):
                    nivel = sum(1 for x in np.iterancestors("{%s}navPoint" % NS["ncx"])) + 1
                    t = np.find("ncx:navLabel/ncx:text", NS)
                    src = np.find("ncx:content", NS).get("src", "")
                    out.append((nivel, (t.text or "").strip() if t is not None else "", cap.get(self.abs(src, href))))
                return out
        return []


def reescribir_epub(origen, salida, cambios):
    """Copia el EPUB cambiando las entradas de `cambios` {nombre: bytes}; mimetype primero."""
    salida = Path(salida)
    fd, tmp = tempfile.mkstemp(suffix=".epub", dir=salida.parent)
    os.close(fd)
    with zipfile.ZipFile(origen) as zi, zipfile.ZipFile(tmp, "w") as zo:
        zo.writestr(zipfile.ZipInfo("mimetype"), b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for info in zi.infolist():
            if info.filename == "mimetype" or info.is_dir():
                continue
            zo.writestr(info.filename, cambios.get(info.filename, zi.read(info)),
                        compress_type=zipfile.ZIP_DEFLATED)
    os.replace(tmp, salida)
    print(f"ok -> {salida} ({salida.stat().st_size // 1024} KB)")


# ---------- lectura ----------
def cmd_info(a):
    tam = Path(a.archivo).stat().st_size // 1024
    if es_epub(a.archivo):
        e = Epub(a.archivo)
        print(f"EPUB {e.opf.get('version')} | {len(e.spine)} capítulos | {tam} KB")
        for k, v in e.meta().items():
            print(f"  {k}: {' | '.join(v)[:150]}")
        tipos = {}
        for _, m, _ in e.manifest.values():
            tipos[m] = tipos.get(m, 0) + 1
        print("  archivos: " + ", ".join(f"{m.split('/')[-1]}={n}" for m, n in sorted(tipos.items())))
        largos = [len(e.texto(n)) for n in e.spine]
        print(f"  texto: {sum(largos)} caracteres; capítulo más largo {max(largos or [0])}")
        return
    d = fitz.open(a.archivo)
    m = {k: v for k, v in d.metadata.items() if v and k not in ("format", "encryption")}
    sin_texto = [i + 1 for i, p in enumerate(d) if len(p.get_text().strip()) < 20]
    r = d[0].rect
    print(f"PDF {d.metadata.get('format', '')} | {d.page_count} págs | {tam} KB | "
          f"{r.width / 72 * 25.4:.0f}x{r.height / 72 * 25.4:.0f} mm | cifrado={d.is_encrypted}")
    for k, v in m.items():
        print(f"  {k}: {v[:150]}")
    print(f"  índice: {len(d.get_toc())} entradas | formulario: {bool(d.is_form_pdf)}")
    if sin_texto:
        print(f"  sin capa de texto ({len(sin_texto)} págs, ¿escaneado? -> ocr): {sin_texto[:20]}")


def cmd_indice(a):
    if es_epub(a.archivo):
        filas = [(n, t, f"cap {c}" if c else "") for n, t, c in Epub(a.archivo).indice()]
    else:
        filas = [(n, t, f"p.{p}") for n, t, p in fitz.open(a.archivo).get_toc()]
    if not filas:
        print("(sin índice)")
    for n, t, donde in filas:
        print(f"{'  ' * (n - 1)}{t}  [{donde}]")


def unidades(a):
    """Itera (etiqueta, texto) por página (PDF) o capítulo (EPUB) dentro del rango pedido."""
    if es_epub(a.archivo):
        e = Epub(a.archivo)
        for i in rango(getattr(a, "cap", None) or getattr(a, "paginas", None), len(e.spine)):
            yield f"cap {i + 1} ({posixpath.basename(e.spine[i])})", e.texto(e.spine[i])
    else:
        d = fitz.open(a.archivo)
        for i in rango(getattr(a, "paginas", None), d.page_count):
            yield f"p.{i + 1}", limpio(d[i].get_text("text", sort=True))


def cmd_buscar(a):
    flags = 0 if a.mayus else re.I
    pat = re.compile(a.patron if a.regex else re.escape(a.patron), flags)
    hits = 0
    for etq, txt in unidades(a):
        plano = txt.replace("\n", " ")
        for m in pat.finditer(plano):
            hits += 1
            if hits <= a.max:
                ini, fin = max(0, m.start() - a.C), min(len(plano), m.end() + a.C)
                print(f"{etq}: ...{plano[ini:m.start()]}[{m.group()}]{plano[m.end():fin]}...")
    print(f"-- {hits} coincidencias" + (f" (mostradas {a.max})" if hits > a.max else ""))


def cmd_texto(a):
    emitir("\n\n".join(f"== {etq} ==\n{txt}" for etq, txt in unidades(a)), a.max, a.out)


def cmd_tablas(a):
    import pdfplumber
    with pdfplumber.open(a.archivo) as pdf:
        for i in rango(a.paginas, len(pdf.pages)):
            for k, t in enumerate(pdf.pages[i].extract_tables(), 1):
                print(f"== p.{i + 1} tabla {k} ({len(t)} filas) ==")
                for fila in t:
                    print("\t".join((c or "").replace("\n", " ") for c in fila))


def pixmap_pil(page, dpi):
    from PIL import Image
    pm = page.get_pixmap(dpi=dpi)
    return Image.frombytes("RGB", (pm.width, pm.height), pm.samples)


def cmd_ocr(a):
    import pytesseract
    d = fitz.open(a.archivo)
    idx = rango(a.paginas, d.page_count)
    if a.buscable:
        out = fitz.open()
        for i in idx:  # OCR de MuPDF: usa TESSDATA_PREFIX, sin archivos temporales de tesseract
            pdfb = d[i].get_pixmap(dpi=300).pdfocr_tobytes(language=a.idioma)
            out.insert_pdf(fitz.open("pdf", pdfb))
        guardar_pdf(out, a.buscable)
        return
    textos = [f"== p.{i + 1} ==\n{limpio(pytesseract.image_to_string(pixmap_pil(d[i], 300), lang=a.idioma))}"
              for i in idx]
    emitir("\n\n".join(textos), a.max, a.out)


def cmd_ver(a):
    carpeta = Path(a.dir or tempfile.mkdtemp(prefix="ver_"))
    carpeta.mkdir(parents=True, exist_ok=True)
    d = fitz.open(a.archivo)  # en EPUB, fitz pagina el libro reflujado
    for i in rango(a.paginas or "1", d.page_count):
        f = carpeta / f"{Path(a.archivo).stem}_p{i + 1}.png"
        d[i].get_pixmap(dpi=a.dpi).save(f)
        print(f)


def cmd_campos(a):
    d = fitz.open(a.archivo)
    n = 0
    for p in d:
        for w in p.widgets():
            n += 1
            print(f"p.{p.number + 1} | {w.field_name} | {w.field_type_string} | {w.field_value!r}")
    print(f"-- {n} campos")


# ---------- edición PDF ----------
def cmd_unir(a):
    out = fitz.open()
    for f in a.entradas:
        out.insert_pdf(fitz.open(f))
    guardar_pdf(out, a.salida)


def cmd_extraer(a):
    d = fitz.open(a.archivo)
    d.select(rango(a.paginas, d.page_count))
    guardar_pdf(d, a.salida, a.archivo)


def cmd_borrar(a):
    d = fitz.open(a.archivo)
    d.delete_pages(rango(a.paginas, d.page_count))
    guardar_pdf(d, a.salida, a.archivo)


def cmd_rotar(a):
    d = fitz.open(a.archivo)
    for i in rango(a.paginas, d.page_count):
        d[i].set_rotation((d[i].rotation + a.grados) % 360)
    guardar_pdf(d, a.salida, a.archivo)


def cmd_comprimir(a):
    antes = Path(a.archivo).stat().st_size // 1024
    d = fitz.open(a.archivo)
    if a.dpi and hasattr(d, "rewrite_images"):
        d.rewrite_images(dpi_threshold=a.dpi + 10, dpi_target=a.dpi, quality=75)
    tmp = Path(a.salida).with_suffix(".tmp.pdf")
    d.save(tmp, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True, clean=True)
    d.close()
    os.replace(tmp, a.salida)
    print(f"ok -> {a.salida}: {antes} KB -> {Path(a.salida).stat().st_size // 1024} KB")


def cmd_llenar(a):
    valores = dict(kv.split("=", 1) for kv in a.pares)
    d = fitz.open(a.archivo)
    hechos = set()
    for p in d:
        for w in p.widgets():
            if w.field_name in valores:
                v = valores[w.field_name]
                w.field_value = (v.lower() in ("1", "si", "sí", "true", "x")) if w.field_type in (
                    fitz.PDF_WIDGET_TYPE_CHECKBOX,) else v
                w.update()
                hechos.add(w.field_name)
    faltan = set(valores) - hechos
    if faltan:
        print(f"campos no encontrados: {sorted(faltan)}")
    guardar_pdf(d, a.salida, a.archivo)


# ---------- edición común ----------
def cmd_meta(a):
    nuevos = {"title": a.titulo, "author": a.autor, "subject": a.asunto}
    if not es_epub(a.archivo):
        d = fitz.open(a.archivo)
        m = d.metadata
        m.update({k: v for k, v in nuevos.items() if v is not None})
        d.set_metadata(m)
        guardar_pdf(d, a.salida, a.archivo)
        return
    e = Epub(a.archivo)
    md = e.opf.find(".//opf:metadata", NS)
    dc = {"title": a.titulo, "creator": a.autor, "language": a.idioma,
          "description": a.asunto, "publisher": a.editorial}
    for campo, valor in dc.items():
        if valor is None:
            continue
        el = md.find(f"dc:{campo}", NS)
        if el is None:
            el = etree.SubElement(md, f"{{{NS['dc']}}}{campo}")
        el.text = valor
    e.z.close()
    reescribir_epub(a.archivo, a.salida,
                    {e.opf_path: etree.tostring(e.opf, xml_declaration=True, encoding="utf-8")})


def cmd_reemplazar(a):
    pat = re.compile(a.viejo if a.regex else re.escape(a.viejo))
    if not es_epub(a.archivo):
        d = fitz.open(a.archivo)
        n = 0
        for p in d:
            rects = []
            if a.regex:
                for m in set(pat.findall(p.get_text())):
                    rects += p.search_for(m)
            else:
                rects = p.search_for(a.viejo)
            n += len(rects)
            if rects and not a.simular:
                spans = [s for b in p.get_text("dict")["blocks"] for l in b.get("lines", [])
                         for s in l["spans"]]
                estilos = []
                for r in rects:  # tamaño, color y línea base del texto original
                    sp = max(spans, key=lambda s: (fitz.Rect(s["bbox"]) & r).get_area(), default=None)
                    estilos.append((r, sp["size"] if sp else r.height * 0.8,
                                    sp["color"] if sp else 0, sp["origin"][1] if sp else r.y1 - r.height * 0.2))
                    p.add_redact_annot(r, fill=False)  # sin relleno: respeta el fondo
                p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)
                if a.nuevo:
                    for r, tam, color, base in estilos:
                        p.insert_text((r.x0, base), a.nuevo, fontsize=tam, fontname="helv",
                                      color=fitz.sRGB_to_pdf(color))
            if rects:
                print(f"p.{p.number + 1}: {len(rects)}")
        print(f"-- {n} reemplazos" + (" (simulado)" if a.simular else ""))
        if not a.simular and n:
            guardar_pdf(d, a.salida, a.archivo)
        return
    e = Epub(a.archivo)
    cambios, total = {}, 0
    for nombre, media, _ in e.manifest.values():
        if "html" not in media:
            continue
        crudo = e.z.read(nombre).decode("utf-8")
        partes = re.split(r"(<[^>]+>)", crudo)
        n, dentro = 0, False
        for i, s in enumerate(partes):
            if s.startswith("<"):
                t = s[1:].lstrip("/").split()[0].lower().rstrip(">") if len(s) > 2 else ""
                if t in ("style", "script"):
                    dentro = not s.startswith("</")
                continue
            if not dentro and s:
                partes[i], k = pat.subn(a.nuevo or "", s)
                n += k
        if n:
            print(f"{nombre}: {n}")
            total += n
            cambios[nombre] = "".join(partes).encode("utf-8")
    print(f"-- {total} reemplazos" + (" (simulado)" if a.simular else ""))
    e.z.close()
    if cambios and not a.simular:
        reescribir_epub(a.archivo, a.salida, cambios)


# ---------- EPUB: desarmar, armar, validar ----------
def cmd_desarmar(a):
    with zipfile.ZipFile(a.archivo) as z:
        z.extractall(a.carpeta)
        print(f"ok -> {a.carpeta} ({len(z.namelist())} archivos)")


def cmd_armar(a):
    raiz = Path(a.carpeta)
    salida = Path(a.salida)
    if not (raiz / "META-INF" / "container.xml").is_file():
        sys.exit(f"{raiz} no tiene META-INF/container.xml: no es un EPUB desarmado")
    with zipfile.ZipFile(salida, "w") as zo:
        zo.writestr(zipfile.ZipInfo("mimetype"), b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for f in sorted(raiz.rglob("*")):
            rel = f.relative_to(raiz).as_posix()
            if f.is_file() and rel != "mimetype" and f.name not in ("Thumbs.db", "desktop.ini", ".DS_Store"):
                zo.write(f, rel, compress_type=zipfile.ZIP_DEFLATED)
    print(f"ok -> {salida} ({salida.stat().st_size // 1024} KB)")


def cmd_validar(a):
    errores = []
    z = zipfile.ZipFile(a.archivo)
    primero = z.infolist()[0]
    if primero.filename != "mimetype" or primero.compress_type != zipfile.ZIP_STORED:
        errores.append("mimetype no es la primera entrada sin comprimir")
    try:
        e = Epub(a.archivo)
    except Exception as ex:
        print(f"ERROR estructura: {ex}")
        sys.exit(1)
    nombres = set(z.namelist())
    for href, media, _ in e.manifest.values():
        if href not in nombres:
            errores.append(f"manifest apunta a archivo inexistente: {href}")
        elif "xhtml" in media:
            try:
                etree.fromstring(z.read(href))
            except etree.XMLSyntaxError as ex:
                errores.append(f"XHTML mal formado: {href}: {ex}")
    declarados = {h for h, _, _ in e.manifest.values()} | {"mimetype", "META-INF/container.xml", e.opf_path}
    sobran = [n for n in nombres if n not in declarados and not n.startswith("META-INF/") and not n.endswith("/")]
    if sobran:
        errores.append(f"archivos fuera del manifest: {sobran[:10]}")
    if not e.spine:
        errores.append("spine vacío")
    m = e.meta()
    for req in ("title", "language", "identifier"):
        if req not in m:
            errores.append(f"falta dc:{req}")
    print("\n".join(errores) if errores else f"ok: {len(e.spine)} capítulos, {len(e.manifest)} archivos")
    print("(estructura básica, no reemplaza a epubcheck)")
    sys.exit(1 if errores else 0)


# ---------- crear EPUB desde Markdown o texto ----------
def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def en_linea(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", t)
    return t


def md_a_xhtml(md):
    """Markdown mínimo a XHTML: encabezados, párrafos, citas, listas y separadores."""
    out, parrafo, lista = [], [], None

    def cerrar():
        nonlocal lista
        if parrafo:
            out.append(f"<p>{en_linea(' '.join(parrafo))}</p>")
            parrafo.clear()
        if lista:
            out.append(f"</{lista}>")
            lista = None

    for linea in md.splitlines():
        l = linea.strip()
        m = re.match(r"(#{1,6})\s+(.*)", l)
        li = re.match(r"([-*+]|\d+[.)])\s+(.*)", l)
        if not l:
            cerrar()
        elif m:
            cerrar()
            n = len(m.group(1))
            out.append(f"<h{n}>{en_linea(m.group(2).strip('# '))}</h{n}>")
        elif re.fullmatch(r"(-\s*){3,}|(\*\s*){3,}", l):
            cerrar()
            out.append('<hr class="separador"/>')
        elif l.startswith(">"):
            cerrar()
            out.append(f"<blockquote><p>{en_linea(l.lstrip('> '))}</p></blockquote>")
        elif li:
            tipo = "ol" if li.group(1)[0].isdigit() else "ul"
            if parrafo or (lista and lista != tipo):
                cerrar()
            if not lista:
                out.append(f"<{tipo}>")
                lista = tipo
            out.append(f"<li>{en_linea(li.group(2))}</li>")
        else:
            if lista:
                cerrar()
            parrafo.append(l)
    cerrar()
    return "\n".join(out)


def capitulos_md(textos):
    """Parte el texto en capítulos por cada '# '; lo que va antes del primero queda como 'Inicio'."""
    caps = []
    for texto in textos:
        actual = None
        for linea in texto.splitlines():
            m = re.match(r"#\s+(.*)", linea.strip())
            if m:
                actual = [m.group(1).strip("# "), [linea]]
                caps.append(actual)
            else:
                if actual is None:
                    if not linea.strip():
                        continue
                    actual = ["Inicio", []]
                    caps.append(actual)
                actual[1].append(linea)
    return [(t, "\n".join(ls)) for t, ls in caps]


CSS_EPUB = """body { font-family: serif; line-height: 1.5; margin: 0 5%; }
h1 { text-align: center; margin: 2em 0 1.5em; page-break-before: always; break-before: page; }
h2, h3 { margin: 1.5em 0 .6em; page-break-after: avoid; break-after: avoid; }
p { margin: 0; text-indent: 1.5em; text-align: justify; }
h1 + p, h2 + p, h3 + p, hr + p, blockquote + p { text-indent: 0; }
blockquote { margin: 1em 2em; font-style: italic; }
blockquote p { text-indent: 0; }
hr.separador { border: 0; margin: 1.5em 0; text-align: center; }
hr.separador::after { content: "* * *"; }
.portada { text-align: center; margin: 0; padding: 0; }
.portada img { max-width: 100%; max-height: 100%; }
"""


def xhtml(titulo, cuerpo, idioma):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            f'xml:lang="{idioma}" lang="{idioma}">\n<head><meta charset="utf-8"/><title>{esc(titulo)}</title>'
            f'<link rel="stylesheet" type="text/css" href="estilo.css"/></head>\n<body>\n{cuerpo}\n</body>\n</html>\n')


def cmd_crear(a):
    import datetime
    import uuid
    rutas = []
    for f in a.fuentes:
        p = Path(f)
        rutas += sorted(x for x in p.iterdir() if x.suffix.lower() in (".md", ".txt")) if p.is_dir() else [p]
    if not rutas:
        sys.exit("no hay archivos .md o .txt de entrada")
    caps = capitulos_md(r.read_text(encoding="utf-8-sig") for r in rutas)
    if not caps:
        sys.exit("las fuentes están vacías")
    idioma, titulo = a.idioma, a.titulo
    autor = a.autor or "Anónimo"
    ident = f"urn:uuid:{uuid.uuid4()}"
    ahora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    archivos = {"OEBPS/estilo.css": CSS_EPUB.encode()}
    manifest = ['<item id="css" href="estilo.css" media-type="text/css"/>',
                '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>']
    spine = []
    if a.portada:
        img = Path(a.portada)
        ext = img.suffix.lower().lstrip(".")
        mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png"}.get(ext)
        if not mime:
            sys.exit("la portada debe ser .jpg o .png")
        archivos[f"OEBPS/portada.{ext}"] = img.read_bytes()
        archivos["OEBPS/portada.xhtml"] = xhtml(titulo, f'<div class="portada"><img src="portada.{ext}" '
                                                        f'alt="{esc(titulo)}"/></div>', idioma).encode()
        manifest += [f'<item id="img-portada" href="portada.{ext}" media-type="{mime}" properties="cover-image"/>',
                     '<item id="portada" href="portada.xhtml" media-type="application/xhtml+xml"/>']
        spine.append('<itemref idref="portada" linear="yes"/>')
    nav = []
    for i, (t, md) in enumerate(caps, 1):
        nombre = f"cap{i:03d}.xhtml"
        archivos[f"OEBPS/{nombre}"] = xhtml(t, md_a_xhtml(md), idioma).encode()
        manifest.append(f'<item id="c{i}" href="{nombre}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="c{i}"/>')
        nav.append(f'<li><a href="{nombre}">{en_linea(t)}</a></li>')
    archivos["OEBPS/nav.xhtml"] = xhtml("Índice", '<nav epub:type="toc" id="toc"><h1>Índice</h1><ol>\n'
                                        + "\n".join(nav) + "\n</ol></nav>", idioma).encode()
    extra = "".join(f"<dc:{k}>{esc(v)}</dc:{k}>" for k, v in
                    (("publisher", a.editorial), ("description", a.asunto)) if v)
    portada_meta = '<meta name="cover" content="img-portada"/>' if a.portada else ""
    archivos["OEBPS/content.opf"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" '
        f'xml:lang="{idioma}">\n<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="uid">{ident}</dc:identifier><dc:title>{esc(titulo)}</dc:title>'
        f'<dc:creator>{esc(autor)}</dc:creator><dc:language>{idioma}</dc:language>{extra}'
        f'<meta property="dcterms:modified">{ahora}</meta>{portada_meta}</metadata>\n'
        f'<manifest>\n{chr(10).join(manifest)}\n</manifest>\n<spine>\n{chr(10).join(spine)}\n</spine>\n'
        '</package>\n').encode()
    archivos["META-INF/container.xml"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" '
        'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
        '<rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
        '</rootfiles></container>\n').encode()
    for nombre, datos in archivos.items():  # todo XHTML debe estar bien formado antes de escribir
        if nombre.endswith((".xhtml", ".opf", ".xml")):
            etree.fromstring(datos)
    salida = Path(a.salida)
    with zipfile.ZipFile(salida, "w") as zo:
        zo.writestr(zipfile.ZipInfo("mimetype"), b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for nombre, datos in archivos.items():
            zo.writestr(nombre, datos, compress_type=zipfile.ZIP_DEFLATED)
    print(f"ok -> {salida} ({len(caps)} capítulos, {salida.stat().st_size // 1024} KB)")


# ---------- CLI ----------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def s(nombre, f, *pos):
        p = sub.add_parser(nombre)
        for x in pos:
            p.add_argument(x)
        p.set_defaults(f=f)
        return p

    s("info", cmd_info, "archivo")
    s("indice", cmd_indice, "archivo")
    p = s("buscar", cmd_buscar, "archivo", "patron")
    p.add_argument("-C", type=int, default=80)
    p.add_argument("--max", type=int, default=30)
    p.add_argument("--regex", action="store_true")
    p.add_argument("--mayus", action="store_true", help="distingue mayúsculas")
    p.add_argument("--paginas")
    p.add_argument("--cap")
    for nombre, f in (("texto", cmd_texto), ("ocr", cmd_ocr)):
        p = s(nombre, f, "archivo")
        p.add_argument("--paginas")
        p.add_argument("--cap")
        p.add_argument("--max", type=int, default=6000)
        p.add_argument("--out")
        if nombre == "ocr":
            p.add_argument("--idioma", default="spa")
            p.add_argument("--buscable", help="PDF de salida con capa de texto")
    p = s("tablas", cmd_tablas, "archivo")
    p.add_argument("--paginas")
    p = s("ver", cmd_ver, "archivo")
    p.add_argument("--paginas")
    p.add_argument("--dpi", type=int, default=70)
    p.add_argument("--dir")
    s("campos", cmd_campos, "archivo")
    p = s("unir", cmd_unir, "salida")
    p.add_argument("entradas", nargs="+")
    for nombre, f in (("extraer", cmd_extraer), ("borrar", cmd_borrar), ("rotar", cmd_rotar)):
        p = s(nombre, f, "archivo", "salida")
        p.add_argument("--paginas", required=True)
        if nombre == "rotar":
            p.add_argument("--grados", type=int, default=90)
    p = s("comprimir", cmd_comprimir, "archivo", "salida")
    p.add_argument("--dpi", type=int)
    p = s("llenar", cmd_llenar, "archivo", "salida")
    p.add_argument("pares", nargs="+")
    p = s("meta", cmd_meta, "archivo", "salida")
    for x in ("--titulo", "--autor", "--idioma", "--asunto", "--editorial"):
        p.add_argument(x)
    p = s("reemplazar", cmd_reemplazar, "archivo", "salida", "viejo")
    p.add_argument("nuevo", nargs="?")
    p.add_argument("--regex", action="store_true")
    p.add_argument("--simular", action="store_true")
    s("desarmar", cmd_desarmar, "archivo", "carpeta")
    s("armar", cmd_armar, "carpeta", "salida")
    s("validar", cmd_validar, "archivo")
    p = s("crear", cmd_crear, "salida")
    p.add_argument("fuentes", nargs="+")
    p.add_argument("--titulo", required=True)
    for x in ("--autor", "--portada", "--asunto", "--editorial"):
        p.add_argument(x)
    p.add_argument("--idioma", default="es")
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
