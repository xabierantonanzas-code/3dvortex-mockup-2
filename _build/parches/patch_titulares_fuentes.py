#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · El salto «de 5 lineas a 3» de los titulares.

Causa: desde que los titulares entran con mascara ya no empiezan transparentes,
asi que si la pagina se (re)carga con el titular a la vista se llega a ver con
la tipografia de reserva —mas ancha: cinco lineas— y, al llegar Instrument
Serif, salta a tres. Antes pasaba lo mismo pero con el texto aun invisible.

Arreglo: las dos Instrument Serif se precargan en la cabecera, y ningun
titular se descubre hasta que estan cargadas (con un tope de 3 s).
Uso: python3 patch_titulares_fuentes.py <carpeta del sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "FUENTES_LISTAS" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

cambia("// ========== MOVIMIENTO (ref. kononenkogroup.com) ==========", '''// Las tipografias de los titulares, pedidas a proposito y con un tope de 3 s:
// ningun titular se descubre antes, para que no se vea con la de reserva.
const FUENTES_LISTAS = (() => {
  try {
    if (!document.fonts || !document.fonts.load) return Promise.resolve();
    const pide = Promise.all([
      document.fonts.load('400 1em "Instrument Serif"'),
      document.fonts.load('italic 400 1em "Instrument Serif"'),
      document.fonts.load('300 1em "Inter"')
    ]).then(() => document.fonts.ready);
    return Promise.race([pide, new Promise(r => setTimeout(r, 3000))]).catch(() => {});
  } catch (e) { return Promise.resolve(); }
})();

// ========== MOVIMIENTO (ref. kononenkogroup.com) ==========''')
cambia('''    mide();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(mide);''',
       '''    mide();
    FUENTES_LISTAS.then(mide);''')
cambia('''    const ioPal = new IntersectionObserver(e => alVer(ioPal)(e), {''',
       '''    const ioPal = new IntersectionObserver(e => FUENTES_LISTAS.then(() => alVer(ioPal)(e)), {''')
p.write_text(s, encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
a = '<link rel="stylesheet" href="/fonts/fonts.css"/>'
assert h.count(a) == 1 and "instrument-serif-latin-400-normal.woff2" not in h
h = h.replace(a, '''<!-- Las tipografias de los titulares, por delante de todo lo demas -->
<link rel="preload" as="font" type="font/woff2" href="/fonts/instrument-serif-latin-400-normal.woff2" crossorigin />
<link rel="preload" as="font" type="font/woff2" href="/fonts/instrument-serif-latin-400-italic.woff2" crossorigin />
''' + a)
p.write_text(h, encoding="utf-8")
print("ok")
