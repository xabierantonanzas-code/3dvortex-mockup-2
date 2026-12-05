#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Portfolio de la portada con la separacion de kononenkogroup.com/work:
tarjetas de tamanos distintos, colocadas a distintas alturas sobre una rejilla
de 12 columnas, con mucho blanco y el rotulo debajo de la foto.
Requiere patch_portada.py. Uso: python3 patch_portfolio_kononenko.py <sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "PATRON_K" not in s, "ya aplicado"
a = s.index("  // Dos columnas, pares a la izquierda e impares a la derecha")
b = s.index("function ProjectInfo(")
c = s.index("  useReveal(filter);", a)
d = s.index("/*#__PURE__*/React.createElement(\"div\", {\n    key: filter,\n    className: \"cols\"", c)
nuevo_datos = '''  // Filas de una o dos tarjetas que se repiten cada ocho proyectos. Cada
  // tarjeta dice en que columna empieza (de 12), cuantas ocupa, su formato y
  // cuanto baja respecto a su vecina: de ahi sale el escalonado.
  const filas = useMemo(() => {
    const out = [];
    let i = 0, k = 0;
    while (i < list.length) {
      const pat = PATRON_K[k++ % PATRON_K.length];
      out.push(pat.map((c, j) => list[i + j] ? [list[i + j], c] : null).filter(Boolean));
      i += pat.length;
    }
    return out;
  }, [list]);
'''
nuevo_vista = '''/*#__PURE__*/React.createElement("div", {
    key: filter,
    className: "kgrid"
  }, filas.map((fila, fi) => /*#__PURE__*/React.createElement("div", {
    key: fi,
    className: "kfila"
  }, fila.map(([pr, c]) => /*#__PURE__*/React.createElement("div", {
    key: pr.slug,
    className: "kcel reveal",
    style: { gridColumn: c.col + " / span " + c.span, "--baja": c.baja }
  }, /*#__PURE__*/React.createElement(Tile, {
    lay: c.span > 6 ? "full" : "pair",
    data: {
      ...pr.cover,
      ar: c.ar,
      t: t(pr.title),
      c: t(pr.cat),
      alt: `${t(pr.title)}${pr.place ? ', ' + pr.place : ''} — ${t(pr.cat)} ${t("by 3D Vortex")}`
    },
    href: urlProyecto(pr.slug)
  }), /*#__PURE__*/React.createElement("a", {
    className: "kpie",
    href: urlProyecto(pr.slug)
  }, /*#__PURE__*/React.createElement("span", {
    className: "kt"
  }, t(pr.title)), /*#__PURE__*/React.createElement("span", {
    className: "kc"
  }, t(pr.cat))))))))));
}
'''
s = s[:a] + nuevo_datos + s[c:d] + nuevo_vista + s[b:]
s = s.replace("function HomeGallery() {", '''// Colocacion de las tarjetas del portfolio (ref. kononenkogroup.com/work).
const PATRON_K = [
  [{ col: 1, span: 6, ar: 'ar-32', baja: '0px' },   { col: 7, span: 6, ar: 'ar-32', baja: '9vw' }],
  [{ col: 1, span: 4, ar: 'ar-11', baja: '11vw' },  { col: 6, span: 7, ar: 'ar-43', baja: '0px' }],
  [{ col: 4, span: 9, ar: 'ar-169', baja: '0px' }],
  [{ col: 2, span: 5, ar: 'ar-11', baja: '0px' }],
  [{ col: 1, span: 7, ar: 'ar-32', baja: '8vw' },   { col: 8, span: 5, ar: 'ar-32', baja: '0px' }]
];
function HomeGallery() {''', 1)
p.write_text(s, encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
ancla = "  /* Aspect ratio helpers */"
assert h.count(ancla) == 1
h = h.replace(ancla, '''  /* ===== Portfolio escalonado sobre 12 columnas (ref. kononenkogroup.com/work) ===== */
  .cluster .kgrid{margin-top:56px}
  .cluster .kfila{display:grid; grid-template-columns:repeat(12, minmax(0,1fr)); column-gap:24px; align-items:start; margin-bottom:clamp(90px,12.5vw,200px)}
  .cluster .kfila:last-child{margin-bottom:0}
  .cluster .kcel{margin-top:var(--baja,0px); min-width:0}
  .cluster .kgrid .shot .cap, .cluster .kgrid .shot::after{display:none}
  .cluster .kpie{display:flex; justify-content:space-between; align-items:baseline; gap:18px; margin-top:14px; color:var(--ink); text-decoration:none}
  .cluster .kpie .kt{font-size:14px; line-height:1.3}
  .cluster .kpie .kc{font-family:var(--font-mono); font-size:10px; letter-spacing:.16em; text-transform:uppercase; color:var(--muted); text-align:right; white-space:nowrap}
  .cluster .kpie:hover .kt{text-decoration:underline; text-underline-offset:3px}
  @media(max-width:900px){
    .cluster .kfila{column-gap:16px; margin-bottom:64px}
    .cluster .kpie .kc{white-space:normal}
  }
  @media(max-width:720px){
    .cluster .kgrid{margin-top:8px}
    .cluster .kfila{display:block; margin-bottom:0}
    .cluster .kcel{margin:0 0 48px}
    .cluster .kcel .shot{aspect-ratio:4/3}
  }

''' + ancla)
p.write_text(h, encoding="utf-8")
print("ok")
