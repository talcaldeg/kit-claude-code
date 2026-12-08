# -*- coding: utf-8 -*-
"""Revisa una portada de libro como la verá el lector y calcula la tapa completa para imprenta.

    python revisar_portada.py <portada.jpg|png> [--uso ebook|sitio|imprenta] [--proporcion 2:3]
                              [--hoja <salida.png>]
    python revisar_portada.py --lomo <páginas> [--papel blanco|crema|bond80] [--corte 6x9]

Revisión (devuelve 1 si algo falla):
  - proporción contra la esperada (2:3 por defecto; tolerancia 1 %);
  - tamaño mínimo según el uso: ebook 1600x2400, imprenta 300 dpi del corte, sitio 600x900;
  - contraste en escala de grises de la miniatura de 80 px: si la portada sin color queda en un
    gris parejo, el título no se distingue en una grilla de tienda ni impreso en blanco y negro.
  - Arma una hoja de contacto (por defecto junto al archivo, <nombre>_revision.png) con la portada
    entera, a 180, 80 y 44 px de ancho sobre fondo claro y oscuro, en grises y desenfocada (si al
    entrecerrar los ojos no se ve la forma del título, la jerarquía no funciona). La hoja se mira;
    los números solo avisan.

Lomo: ancho del lomo y medidas de la tapa completa (contratapa + lomo + portada) con sangrado de
3,2 mm (0,125"). Grosor por página de Amazon KDP (blanco 0,0572 mm, crema 0,0635 mm); bond80 es
papel bond de 80 g, 0,1 mm por hoja. Confirmar siempre con la imprenta: el papel real manda.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageStat

MINIMOS = {"ebook": (1600, 2400), "sitio": (600, 900)}
GROSOR_MM = {"blanco": 0.0572, "crema": 0.0635, "bond80": 0.05}  # por página (bond: 0,1 mm la hoja)
SANGRADO_MM = 3.175
CONTRASTE_MIN = 0.16  # desviación de luminancia (0 a 1) de la miniatura en grises


def contraste(im: Image.Image) -> float:
    mini = ImageOps.grayscale(im).resize((80, round(80 * im.height / im.width)), Image.LANCZOS)
    return ImageStat.Stat(mini).stddev[0] / 255


def hoja(im: Image.Image, salida: Path):
    alto = 600
    entera = im.resize((round(alto * im.width / im.height), alto), Image.LANCZOS)
    piezas = [("entera", entera)]
    for ancho in (180, 80, 44):
        piezas.append((f"{ancho} px", im.resize((ancho, round(ancho * im.height / im.width)), Image.LANCZOS)))
    gris = ImageOps.grayscale(entera.resize((180, round(180 * im.height / im.width)))).convert("RGB")
    borrosa = entera.resize((180, round(180 * im.height / im.width))).filter(ImageFilter.GaussianBlur(4))
    piezas += [("grises", gris), ("desenfocada", borrosa)]
    margen = 24
    ancho_total = sum(p.width for _, p in piezas) + margen * (len(piezas) + 1)
    lienzo = Image.new("RGB", (ancho_total, (alto + margen * 3) * 2), "white")
    d = ImageDraw.Draw(lienzo)
    for fila, fondo in enumerate(("#f4f4f4", "#1b1b1b")):
        y0 = fila * (alto + margen * 3)
        d.rectangle([0, y0, ancho_total, y0 + alto + margen * 3], fill=fondo)
        x = margen
        tinta = "#222" if fila == 0 else "#ddd"
        for nombre, p in piezas:
            lienzo.paste(p, (x, y0 + margen))
            d.text((x, y0 + margen + alto + 6), nombre, fill=tinta)
            x += p.width + margen
    lienzo.save(salida)


def revisar(a) -> int:
    im = Image.open(a.portada).convert("RGB")
    w, h = im.size
    fallas = []
    pw, ph = (float(v) for v in a.proporcion.split(":"))
    if abs((w / h) / (pw / ph) - 1) > 0.01:
        fallas.append(f"proporción {w}x{h} = {w / h:.3f}; se esperaba {a.proporcion} = {pw / ph:.3f}")
    if a.uso == "imprenta":
        cw, ch = (float(v) for v in a.corte.split("x"))
        minimo = (round(cw * 300), round(ch * 300))
    else:
        minimo = MINIMOS[a.uso]
    if w < minimo[0] or h < minimo[1]:
        fallas.append(f"tamaño {w}x{h} bajo el mínimo de {a.uso} ({minimo[0]}x{minimo[1]})")
    c = contraste(im)
    if c < CONTRASTE_MIN:
        fallas.append(f"contraste en grises de la miniatura {c:.2f} < {CONTRASTE_MIN}: sin color queda pareja")
    salida = Path(a.hoja) if a.hoja else Path(a.portada).with_name(Path(a.portada).stem + "_revision.png")
    hoja(im, salida)
    print(f"{Path(a.portada).name}: {w}x{h}, contraste {c:.2f}. Hoja: {salida}")
    for f in fallas:
        print("FALLA:", f)
    return 1 if fallas else 0


def lomo(a) -> int:
    cw, ch = (float(v) * 25.4 for v in a.corte.split("x"))
    ancho_lomo = a.lomo * GROSOR_MM[a.papel]
    total_w = 2 * cw + ancho_lomo + 2 * SANGRADO_MM
    total_h = ch + 2 * SANGRADO_MM
    print(f"Lomo: {ancho_lomo:.1f} mm ({a.lomo} págs., papel {a.papel}).")
    print(f"Tapa completa con sangrado: {total_w:.1f} x {total_h:.1f} mm = "
          f"{round(total_w / 25.4 * 300)} x {round(total_h / 25.4 * 300)} px a 300 dpi.")
    if ancho_lomo < 6:
        print("Lomo de menos de 6 mm: sin texto en el lomo (KDP no lo acepta bajo 79 páginas).")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("portada", nargs="?")
    ap.add_argument("--uso", choices=["ebook", "sitio", "imprenta"], default="ebook")
    ap.add_argument("--proporcion", default="2:3")
    ap.add_argument("--corte", default="6x9", help="ancho x alto en pulgadas (6x9, 5.5x8.5, 5x8)")
    ap.add_argument("--hoja")
    ap.add_argument("--lomo", type=int, metavar="PAGINAS")
    ap.add_argument("--papel", choices=list(GROSOR_MM), default="crema")
    a = ap.parse_args()
    if a.lomo:
        sys.exit(lomo(a))
    if not a.portada:
        ap.error("falta la portada (o --lomo)")
    sys.exit(revisar(a))


if __name__ == "__main__":
    main()
