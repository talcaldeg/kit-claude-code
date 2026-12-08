"""Busca un libro en las bibliotecas libres y calcula si está en dominio público.

Uso:
    python buscar_libro.py "<título>" [--autor "<autor>"] [--idioma es|en|fr|...] [--json]
    python buscar_libro.py --muerte <año> [--publicado <año>]   (solo el cálculo de plazos)

Consulta, en paralelo y sin claves: Project Gutenberg (Gutendex), Internet Archive,
Open Library, Wikisource (es, en, fr) y Wikidata (fecha de muerte del autor). Imprime
cada hallazgo con su enlace y si se descarga libre o es préstamo controlado, y al final el
dictamen de plazos para Chile, la UE, España, EE.UU. y México.

El dictamen ubica, no concluye: la fecha de muerte se coteja con una fuente seria y la
edición concreta (traductor, editor, notas) se revisa aparte (ver SKILL.md).
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "buscar-libros-skill/1.0"}
HOY = dt.date.today()


def get_json(url, timeout=45, intentos=2):
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if i == intentos - 1:
                raise


def q(s):
    return urllib.parse.quote(s)


# ---------- fuentes ----------

def gutenberg_opds(titulo, autor):
    """Respaldo cuando Gutendex está caído: el catálogo OPDS del propio Gutenberg."""
    import re
    import xml.etree.ElementTree as ET
    url = f"https://www.gutenberg.org/ebooks/search.opds/?query={q(titulo + (' ' + autor if autor else ''))}"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        raiz = ET.fromstring(r.read())
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in raiz.findall("a:entry", ns):
        m = re.search(r"/ebooks/(\d+)", e.findtext("a:id", "", ns))
        if not m:
            continue  # entradas de navegación, no libros
        out.append({"fuente": "Gutenberg", "titulo": e.findtext("a:title", "", ns),
                    "autor": e.findtext("a:content", "", ns), "acceso": "descarga libre",
                    "url": f"https://www.gutenberg.org/ebooks/{m.group(1)}",
                    "epub": f"https://www.gutenberg.org/ebooks/{m.group(1)}.epub3.images"})
    return out[:8]


def gutenberg(titulo, autor, idioma):
    url = f"https://gutendex.com/books?search={q(titulo + (' ' + autor if autor else ''))}"
    if idioma:
        url += f"&languages={idioma}"
    out = []
    try:
        datos = get_json(url)
    except Exception:
        return gutenberg_opds(titulo, autor)
    for b in datos.get("results", [])[:8]:
        fmts = b.get("formats", {})
        epub = next((v for k, v in fmts.items() if "epub" in k), None)
        autores = "; ".join(
            f"{a['name']} ({a.get('birth_year')}-{a.get('death_year')})" for a in b.get("authors", []))
        out.append({
            "fuente": "Gutenberg", "titulo": b["title"], "autor": autores,
            "idioma": ",".join(b.get("languages", [])), "acceso": "descarga libre",
            "url": f"https://www.gutenberg.org/ebooks/{b['id']}", "epub": epub,
            "muerte": next((a.get("death_year") for a in b.get("authors", []) if a.get("death_year")), None),
        })
    return out


def _muerte_en(creador):
    """Año de muerte desde un creador de catálogo tipo 'Dickens, Charles, 1812-1870'."""
    import re
    texto = "; ".join(creador) if isinstance(creador, list) else (creador or "")
    m = re.search(r"\b1[5-9]\d\d\s*-\s*(1[5-9]\d\d|20[0-2]\d)\b", texto)
    return int(m.group(1)) if m else None


def internet_archive(titulo, autor, idioma):
    partes = [f'title:("{titulo}")', "mediatype:texts"]
    if autor:
        partes.append(f'creator:("{autor}")')
    params = [("q", " AND ".join(partes)), ("rows", "8"), ("output", "json")]
    for f in ("identifier", "title", "creator", "date", "language", "access-restricted-item", "downloads"):
        params.append(("fl[]", f))
    params.append(("sort[]", "downloads desc"))
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(params)
    out = []
    for d in get_json(url).get("response", {}).get("docs", []):
        restr = str(d.get("access-restricted-item", "false")).lower() == "true"
        lang = d.get("language")
        out.append({
            "fuente": "Internet Archive", "titulo": d.get("title"),
            "autor": "; ".join(d["creator"]) if isinstance(d.get("creator"), list) else d.get("creator"),
            "fecha": (d.get("date") or "")[:10],
            "idioma": ",".join(lang) if isinstance(lang, list) else lang,
            "acceso": ("PRÉSTAMO CONTROLADO (no redistribuible)" if restr
                       else "descarga abierta (no prueba dominio público: revisar edición)"),
            "muerte": _muerte_en(d.get("creator")),
            "url": f"https://archive.org/details/{d['identifier']}",
        })
    return out


def open_library(titulo, autor, idioma):
    url = (f"https://openlibrary.org/search.json?title={q(titulo)}"
           + (f"&author={q(autor)}" if autor else "")
           + "&limit=8&fields=key,title,author_name,author_key,first_publish_year,language,ebook_access,ia")
    out = []
    for d in get_json(url).get("docs", []):
        out.append({
            "fuente": "Open Library", "titulo": d.get("title"),
            "autor": "; ".join(d.get("author_name", [])[:3]),
            "fecha": d.get("first_publish_year"),
            "idioma": ",".join((d.get("language") or [])[:5]),
            "acceso": {"public": "descarga libre", "borrowable": "préstamo controlado",
                       "printdisabled": "solo personas con discapacidad",
                       "no_ebook": "sin ebook (solo ficha)"}.get(d.get("ebook_access"), d.get("ebook_access")),
            "url": f"https://openlibrary.org{d['key']}",
        })
    return out


def wikisource(titulo, autor, idioma):
    out = []
    for lang in ([idioma] if idioma else ["es", "en", "fr"]):
        url = (f"https://{lang}.wikisource.org/w/api.php?action=query&list=search&format=json"
               f"&srlimit=5&srsearch={q('intitle:' + chr(34) + titulo + chr(34))}")
        for r in get_json(url).get("query", {}).get("search", []):
            out.append({
                "fuente": f"Wikisource {lang}", "titulo": r["title"], "acceso": "texto libre (exporta EPUB/PDF)",
                "url": f"https://{lang}.wikisource.org/wiki/{q(r['title'].replace(' ', '_'))}",
            })
    return out


def muerte_wikidata(autor):
    """Devuelve [(etiqueta, descripción, año muerte, QID)] de los primeros candidatos."""
    if not autor:
        return []
    s = get_json("https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=es"
                 f"&uselang=es&type=item&limit=4&search={q(autor)}")
    ids = [x["id"] for x in s.get("search", [])]
    if not ids:
        return []
    ents = get_json("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json"
                    f"&props=claims|labels|descriptions&languages=es|en&ids={'|'.join(ids)}")["entities"]
    out = []
    for qid in ids:
        e = ents[qid]
        cl = e.get("claims", {})
        if "P31" in cl and not any(c["mainsnak"].get("datavalue", {}).get("value", {}).get("id") == "Q5"
                                   for c in cl["P31"]):
            continue  # no es una persona
        anio = None
        for c in cl.get("P570", []):
            t = c["mainsnak"].get("datavalue", {}).get("value", {}).get("time")
            if t:
                anio = int(t[1:5])
                break
        lab = e.get("labels", {}).get("es", e.get("labels", {}).get("en", {})).get("value", qid)
        desc = e.get("descriptions", {}).get("es", e.get("descriptions", {}).get("en", {})).get("value", "")
        out.append((lab, desc, anio, qid))
    return out


# ---------- plazos ----------

def dictamen(muerte, publicado=None):
    """Año en que la obra queda libre (1 de enero) en cada jurisdicción."""
    a = HOY.year
    filas = []
    if muerte:
        filas.append(("Chile (vida + 70)", muerte + 71))
        filas.append(("UE, Reino Unido, Argentina, Perú (vida + 70)", muerte + 71))
        # España: autores muertos antes del 7-dic-1987 tienen vida + 80
        filas.append(("España" + (" (vida + 80, murió antes de 1987)" if muerte < 1987 else " (vida + 70)"),
                      muerte + (81 if muerte < 1987 else 71)))
        filas.append(("México (vida + 100)", muerte + 101))
    if publicado:
        filas.append(("EE.UU. (publicado + 95, regla de 1978 hacia atrás)", publicado + 96))
    lineas = []
    for jur, libre in filas:
        estado = "LIBRE" if a >= libre else f"protegido hasta el 31-dic-{libre - 1}"
        lineas.append(f"  {jur:62s} {estado}")
    if publicado and 1930 < publicado < 1964:
        lineas.append("  EE.UU. 1931-1963: libre si NO se renovó (Stanford/CCE), salvo obra extranjera restaurada por la URAA (1996).")
    if muerte and not publicado:
        lineas.append("  EE.UU.: falta --publicado (año de la 1.ª publicación) para calcularlo.")
    lineas.append("  Colombia: vida + 80. Francia: + 30 años si el autor fue «mort pour la France».")
    lineas.append("  Traducción o edición anotada: el traductor y el editor tienen su propio plazo; calcular aparte.")
    return "\n".join(lineas)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("titulo", nargs="?")
    p.add_argument("--autor")
    p.add_argument("--idioma", help="código ISO de 2 letras (es, en, fr, it, la, de)")
    p.add_argument("--muerte", type=int, help="año de muerte del autor, si ya se sabe")
    p.add_argument("--publicado", type=int, help="año de la primera publicación (para EE.UU.)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if not a.titulo and not a.muerte:
        p.print_help()
        return 1
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    res, errores, candidatos = [], [], []
    if a.titulo:
        fuentes = {"Gutenberg": gutenberg, "Internet Archive": internet_archive,
                   "Open Library": open_library, "Wikisource": wikisource}
        with cf.ThreadPoolExecutor(6) as ex:
            futs = {ex.submit(f, a.titulo, a.autor, a.idioma): n for n, f in fuentes.items()}
            fut_wd = ex.submit(muerte_wikidata, a.autor) if a.autor and not a.muerte else None
            for f in cf.as_completed(futs):
                try:
                    res.extend(f.result())
                except Exception as e:  # una fuente caída no tumba las demás
                    errores.append(f"{futs[f]}: {e}")
            if fut_wd:
                try:
                    candidatos = fut_wd.result()
                except Exception as e:
                    errores.append(f"Wikidata: {e}")

    muerte = a.muerte
    if not muerte:
        muerte = next((r.get("muerte") for r in res if r.get("muerte")), None)
        if not muerte and candidatos:
            muerte = candidatos[0][2]

    if a.json:
        print(json.dumps({"resultados": res, "wikidata": candidatos, "muerte_usada": muerte,
                          "errores": errores}, ensure_ascii=False, indent=1))
        return 0

    orden = ["Gutenberg", "Wikisource", "Internet Archive", "Open Library"]
    res.sort(key=lambda r: next((i for i, o in enumerate(orden) if r["fuente"].startswith(o)), 9))
    for r in res:
        extra = " | ".join(str(r[k]) for k in ("autor", "fecha", "idioma") if r.get(k))
        print(f"[{r['fuente']}] {r['titulo']}" + (f" - {extra}" if extra else ""))
        print(f"    {r['acceso']}: {r['url']}" + (f"\n    EPUB: {r['epub']}" if r.get("epub") else ""))
    if not res and a.titulo:
        print("Sin resultados: probar otro título (original, sin artículo), solo el apellido o otro idioma.")
    if candidatos:
        print("\nWikidata (cotejar que sea la persona correcta):")
        for lab, desc, anio, qid in candidatos:
            print(f"  {lab} - {desc} - muerte: {anio or '?'} - https://www.wikidata.org/wiki/{qid}")
    for e in errores:
        print(f"(fuente caída: {e})")

    print(f"\nDictamen al {HOY:%d-%m-%Y}" + (f" (muerte {muerte})" if muerte else " (sin año de muerte)") + ":")
    print(dictamen(muerte, a.publicado))
    return 0


if __name__ == "__main__":
    sys.exit(main())
