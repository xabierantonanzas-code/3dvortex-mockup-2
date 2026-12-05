#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Portada: imagen de cabecera (Kindergarten Kreuzgut) y portfolio
en dos columnas desplazadas, con mas aire, como en la web de referencia
(vizio3.com). Uso: python3 patch_portada.py <carpeta del sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])

def cambia(s, viejo, nuevo, n=1):
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    return s.replace(viejo, nuevo)

p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "function HeroImg" not in s, "ya aplicado"

# --- imagen de cabecera
s = cambia(s, "function Statement({", '''// Imagen de cabecera de la portada. Es un enlace a la ficha del proyecto.
const HERO = { slug: "kindergarten-kreuzgut-viz", img: P.hero };
function HeroImg() {
  const pr = PROJECT_BY_SLUG[HERO.slug];
  const rotulo = pr ? t(pr.title) + (pr.place ? " — " + pr.place : "") : "";
  return /*#__PURE__*/React.createElement("a", {
    className: "hero-img",
    href: urlProyecto(HERO.slug),
    "aria-label": rotulo
  }, /*#__PURE__*/React.createElement(Pic, {
    src: HERO.img,
    sizes: "100vw",
    alt: rotulo + (pr ? " — " + t(pr.cat) + " " + t("by 3D Vortex") : ""),
    loading: "eager",
    fetchpriority: "high"
  }), /*#__PURE__*/React.createElement("span", {
    className: "pie"
  }, rotulo));
}
function Statement({''')
s = cambia(s, '''view === 'home' && /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement(Statement, {''',
              '''view === 'home' && /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement(HeroImg, null), /*#__PURE__*/React.createElement(Statement, {''')

# --- portfolio en dos columnas desplazadas
a = s.index("  const rows = useMemo(() => buildHomeRows(list), [list]);")
s = s[:a] + '''  // Dos columnas, pares a la izquierda e impares a la derecha, con formatos
  // que se alternan. `order` guarda el orden real para el movil, donde las dos
  // columnas se funden en una.
  const cols = useMemo(() => {
    const c = [[], []];
    list.forEach((pr, i) => c[i % 2].push([pr, i]));
    return c;
  }, [list]);
  const FORMATOS = [['ar-11', 'ar-43', 'ar-32', 'ar-43'], ['ar-43', 'ar-32', 'ar-43', 'ar-11']];
''' + s[a + len("  const rows = useMemo(() => buildHomeRows(list), [list]);\n"):]
a = s.index("rows.map((row, ri) => /*#__PURE__*/React.createElement(\"div\", {\n    key: filter + '-' + ri,")
b = s.index("function ProjectInfo(")
s = s[:a] + '''/*#__PURE__*/React.createElement("div", {
    key: filter,
    className: "cols"
  }, cols.map((col, ci) => /*#__PURE__*/React.createElement("div", {
    key: ci,
    className: "col"
  }, col.map(([pr, i], k) => /*#__PURE__*/React.createElement("div", {
    key: pr.slug,
    className: "cel reveal",
    style: { order: i }
  }, /*#__PURE__*/React.createElement(Tile, {
    lay: "pair",
    always: true,
    data: {
      ...pr.cover,
      ar: FORMATOS[ci][k % 4],
      t: t(pr.title),
      c: t(pr.cat),
      alt: `${t(pr.title)}${pr.place ? ', ' + pr.place : ''} — ${t(pr.cat)} ${t("by 3D Vortex")}`
    },
    href: urlProyecto(pr.slug)
  }))))))));
}
''' + s[b:]
p.write_text(s, encoding="utf-8")

# --- estilos
p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
h = cambia(h, "  /* Aspect ratio helpers */", '''  /* ===== Imagen de cabecera de la portada, 05-12-2026 ===== */
  .hero-img{display:block; position:relative; width:100%; height:min(78vh, 56.25vw); min-height:300px; overflow:hidden; background:var(--bg-2)}
  .hero-img picture, .hero-img img{display:block; width:100%; height:100%}
  .hero-img img{object-fit:cover; object-position:50% 58%}
  .hero-img::after{content:""; position:absolute; left:0; right:0; bottom:0; height:34%; background:linear-gradient(0deg, rgba(8,18,30,.5), rgba(8,18,30,0)); pointer-events:none}
  .hero-img .pie{position:absolute; left:max(48px, calc((100vw - 1400px) / 2 + 48px)); bottom:26px; z-index:1; color:#fff; font-family:var(--font-mono); font-size:11px; letter-spacing:.2em; text-transform:uppercase}
  .hero-img + .statement{padding-top:96px}
  @media(max-width:720px){ .hero-img{height:62vw} .hero-img .pie{left:20px; bottom:16px; font-size:10px} .hero-img + .statement{padding-top:52px} }

  /* ===== Portfolio en dos columnas desplazadas, con aire (ref. vizio3.com) ===== */
  .cluster{padding-bottom:120px}
  .cluster .cols{display:grid; grid-template-columns:1fr 1fr; column-gap:clamp(36px,5.6vw,96px); align-items:start; max-width:1180px; margin:26px auto 0}
  .cluster .cols .col{display:flex; flex-direction:column; gap:clamp(36px,5.6vw,96px); min-width:0}
  .cluster .cols .col:nth-child(2){margin-top:clamp(72px,13vw,210px)}
  @media(max-width:720px){
    .cluster{padding-bottom:56px}
    .cluster .cols{display:flex; flex-direction:column; gap:22px; margin-top:0}
    .cluster .cols .col{display:contents}
  }

  /* Aspect ratio helpers */''')
p.write_text(h, encoding="utf-8")
print("ok")
