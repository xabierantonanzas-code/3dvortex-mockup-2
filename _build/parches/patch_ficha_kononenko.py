#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Cinco cambios para acercar la web a kononenkogroup.com
(analisis de /work/millenium-park):

 1. Menu flotante y transparente; el texto se invierte segun lo que tenga
    debajo (mix-blend-mode:difference). La cabecera de la portada pasa a
    ocupar la pantalla entera, menu incluido.
 2. La ficha arranca con la portada del proyecto a pantalla completa, el
    titulo abajo a la izquierda y el año, enorme, abajo a la derecha.
 3. Debajo: datos pequeños a la izquierda y la descripcion, grande y en
    serif, a la derecha.
 4. Galeria de la ficha escalonada, con mucho blanco, sin marcos, esquinas
    ni rotulos encima. (El filo se conserva solo en las maquetas impresas,
    que son blancas sobre blanco.)
 5. Rotulos en sans pequeña y oscura en vez de monoespaciada mayuscula gris.

Requiere los parches anteriores del dia. Uso: python3 patch_ficha_kononenko.py <sitio>
"""
import pathlib, re, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "phero" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

# ------------------------------------------------ 1 · el menu sabe si esta sobre una foto
cambia('function Nav({ lang, setLang }) {\n  const [open, setOpen] = useState(false);', "function Nav({ lang, setLang }) {\n  const [open, setOpen] = useState(false);\n  // Sobre una foto de cabecera el menu va en blanco, con un velo detras; en el\n  // resto de la pagina se invierte contra lo que tenga debajo.\n  const [sobreFoto, setSobreFoto] = useState(false);\n  const miraFoto = () => {\n    const h = document.querySelector('.hero-img, .phero');\n    setSobreFoto(!!h && h.getBoundingClientRect().bottom > 70);\n  };\n  useEffect(() => {\n    window.addEventListener('scroll', miraFoto, { passive: true });\n    window.addEventListener('resize', miraFoto);\n    return () => {\n      window.removeEventListener('scroll', miraFoto);\n      window.removeEventListener('resize', miraFoto);\n    };\n  }, []);\n  useEffect(miraFoto);   // tambien al cambiar de vista")
cambia('  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("nav", {\n    className: "nav"\n  },', '  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("nav", {\n    className: "nav" + (sobreFoto ? " sobre-foto" : "")\n  },')

# ------------------------------------------------ 2 y 3 · cabecera de la ficha
a = s.index('''  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("section", {
    className: "pview"''')
b = s.index('''/*#__PURE__*/React.createElement("section", {
    className: "cluster"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, proj.rows.map(''', a)
s = s[:a] + '''  const info = INFO[proj.slug] || {};
  const portada = proj.cover.img2 || proj.cover.img;
  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("section", {
    className: "phero"
  }, /*#__PURE__*/React.createElement(Pic, {
    src: portada,
    sizes: "100vw",
    alt: `${t(proj.title)}${proj.place ? ', ' + proj.place : ''} — ${t(proj.cat)} ${t("by 3D Vortex")}`,
    loading: "eager",
    fetchpriority: "high",
    style: { objectPosition: proj.cover.fit || '50% 50%' }
  }), /*#__PURE__*/React.createElement("div", {
    className: "phero-in"
  }, /*#__PURE__*/React.createElement(TW, { tag: "h1", cls: "phero-t", partes: [t(proj.title)] }),
  info.year ? /*#__PURE__*/React.createElement("div", { className: "phero-n", "aria-hidden": "true" }, info.year) : null)),
  /*#__PURE__*/React.createElement("section", {
    className: "pview"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement(ProjectInfo, {
    proj: proj,
    slug: slug,
    pi: pi,
    onPano: onPano
  }))), ''' + s[b:]

a = s.index("function ProjectInfo({ proj }) {")
b = s.index("function VideoBlock(", a)
s = s[:a] + '''function ProjectInfo({ proj, slug, pi, onPano }) {
  const i = INFO[proj.slug] || {};
  const e = React.createElement;
  const filas = [
    [t("Project · ").replace(/\\s*·\\s*$/, ''), String(pi + 1).padStart(2, '0') + " / " + String(PROJECTS.length).padStart(2, '0')],
    i.by ? [t("Commissioned by"), i.by.url ? e("a", { href: i.by.url, target: "_blank", rel: "noopener" }, i.by.n, " \\u2197") : i.by.n] : null,
    i.client ? [t("Client"), t(i.client)] : null,
    proj.place ? [t("Location"), proj.place] : null,
    i.year ? [t("Year"), i.year] : null,
    i.ctx ? [t("Brief"), t(i.ctx)] : null,
    i.svc ? [t("Our work"), t(i.svc)] : null
  ].filter(Boolean);
  const otras = hermanas(slug).filter(h => h.cat !== proj.cat);
  // Datos pequeños a la izquierda; la descripcion, grande, a la derecha.
  return e("div", { className: "pinfo" },
    e("div", { className: "pi-izq reveal" },
      e("dl", { className: "pi-dl" }, filas.map(([k, v]) =>
        e(React.Fragment, { key: k }, e("dt", null, k), e("dd", null, v)))),
      e("div", { className: "pmeta" },
        e("span", null, t(proj.cat)),
        otras.map(h => e("a", { key: h.slug, className: "pill-otra", href: urlProyecto(h.slug) }, t(h.cat), " \\u2192")),
        proj.has360 && e("button", {
          type: "button",
          className: "pill360",
          onClick: () => {
            const first = proj.rows.flatMap(r => r.items).find(x => x.pano);
            if (first) onPano(first.pano);
          }
        }, t("⟳ Enter 360° Virtual Tour")))),
    e("div", { className: "pi-txt" },
      (i.sub || i.desc) ? e(TW, {
        tag: "p",
        cls: "pi-grande",
        partes: [[i.sub ? t(i.sub).replace(/[.\\s]+$/, '') + '.' : '', i.desc ? t(i.desc) : ''].filter(Boolean).join(' ')]
      }) : null));
}
''' + s[b:]

# ------------------------------------------------ 4 · galeria de la ficha
cambia('''/*#__PURE__*/React.createElement("section", {
    className: "cluster"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, proj.rows.map(''', '''/*#__PURE__*/React.createElement("section", {
    className: "cluster pgal" + (proj.service === 'print' ? ' con-filo' : '')
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, proj.rows.map(''')
cambia('''    className: "kcel reveal",''', '''    className: "kcel reveal" + (pr.service === 'print' ? ' con-filo' : ''),''')
# lo que va sobre la portada de la ficha se descubre como lo de la portada de la home
cambia('''if (el.closest(".hero-img")) FUENTES_LISTAS''', '''if (el.closest(".hero-img, .phero")) FUENTES_LISTAS''')

# ------------------------------------------------ 5 · rotulos en linea (style)
cambia('''      fontFamily: 'var(--font-mono)',
      fontSize: 11,
      letterSpacing: '.14em',
      textTransform: 'uppercase',
      color: 'var(--muted)\'''', '''      fontSize: 12.5,
      color: 'var(--muted)\'''')
cambia('''      fontFamily: 'var(--font-mono)',
      fontSize: 11,
      letterSpacing: '.22em',
      textTransform: 'uppercase',
      color: 'var(--muted)',''', '''      fontSize: 12.5,
      color: 'var(--muted)',''')
p.write_text(s, encoding="utf-8")

# =================================================================== estilos
p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
assert "KONONENKO · ficha" not in h

# 5 · en cada regla que usaba la monoespaciada: fuera mayusculas y tracking,
# y los cuerpos de 10-11 px suben a 12,5.
def sin_mono(m):
    b = m.group(0)
    b = b.replace("text-transform:uppercase", "text-transform:none")
    b = re.sub(r"letter-spacing:\s*[-.\d]+em", "letter-spacing:0", b)
    b = re.sub(r"font-size:\s*(10\.5|10|11)px", "font-size:12.5px", b)
    return b
h, n = re.subn(r"\{[^{}]*var\(--font-mono\)[^{}]*\}", sin_mono, h)
print("reglas con monoespaciada:", n)
a = '--font-mono:"JetBrains Mono",ui-monospace,monospace;'
assert h.count(a) == 1
h = h.replace(a, '--font-mono:"Inter",system-ui,sans-serif; /* era JetBrains Mono: los rotulos van ahora en sans */')
assert h.count("--muted:#8a99a8") == 2
h = h.replace("--muted:#8a99a8", "--muted:#5d6f81")   # 5,2:1 sobre blanco (antes 2,9:1)

BLOQUE = '''
  /* ================= KONONENKO · ficha, menu y rotulos · 05-12-2026 ================= */

  /* --- 1 · menu flotante: sin barra; el texto se invierte sobre lo que tenga debajo */
  .nav{position:fixed; top:0; left:0; right:0; background:transparent; -webkit-backdrop-filter:none; backdrop-filter:none; border-bottom:0; mix-blend-mode:difference; color:#fff}
  .nav .nav-left a, .nav .nav-left a:hover, .nav .nav-right, .nav .lang-btn, .nav .lang-btn:hover{color:#fff}
  .nav .nav-left a{opacity:.92} .nav .nav-left a:hover{opacity:1}
  .nav .lang-btn{opacity:.62} .nav .lang-btn.on, .nav .lang-btn:hover{opacity:1}
  .nav .lang{color:#fff}
  .nav .nav-logo svg{filter:brightness(0) invert(1)}
  .nav .burger{border-color:rgba(255,255,255,.55)} .nav .burger span{background:#fff}
  /* Sobre la foto de cabecera, blanco normal con un velo arriba: la inversion
     falla justo en los tonos medios (un verde, un cielo gris). */
  .nav.sobre-foto{mix-blend-mode:normal}
  .hero-img::before, .phero::before{content:""; position:absolute; z-index:1; left:0; right:0; top:0; height:200px; background:linear-gradient(180deg, rgba(8,18,30,.52), rgba(8,18,30,.18) 55%, rgba(8,18,30,0)); pointer-events:none}
  .mobile-menu{inset:0; padding-top:112px}
  .hero-img{height:100vh; height:100svh}
  @media(max-width:720px){ .hero-img{height:100svh} }
  .tour{padding-top:150px}

  /* --- 2 · la ficha arranca con su portada a pantalla completa */
  .phero{position:relative; height:100vh; height:100svh; min-height:460px; overflow:hidden; background:var(--bg-2)}
  .phero picture, .phero img{display:block; width:100%; height:100%}
  .phero img{object-fit:cover; animation:heroAparece 1.6s cubic-bezier(.19,1,.22,1) both, heroZoom 20s cubic-bezier(.25,.6,.3,1) both}
  .phero::after{content:""; position:absolute; left:0; right:0; bottom:0; height:46%; background:linear-gradient(0deg, rgba(8,18,30,.6), rgba(8,18,30,.16) 58%, rgba(8,18,30,0)); pointer-events:none}
  .phero-in{position:absolute; z-index:1; left:max(48px, calc((100vw - 1400px) / 2 + 48px)); right:max(48px, calc((100vw - 1400px) / 2 + 48px)); bottom:clamp(26px,3.2vw,46px); display:flex; justify-content:space-between; align-items:flex-end; gap:28px; color:#fff}
  .phero-t{font-family:var(--font-ui); font-weight:300; font-size:clamp(32px,4.3vw,62px); line-height:1; letter-spacing:-.03em; margin:0; max-width:13ch; text-wrap:balance}
  .phero-n{font-family:var(--font-display); font-size:clamp(70px,9.6vw,138px); line-height:.78; letter-spacing:-.03em; white-space:nowrap}
  @media(max-width:720px){ .phero-in{left:20px; right:20px; bottom:24px} .phero-n{font-size:64px} }

  /* --- 3 · datos pequeños a la izquierda, descripcion grande a la derecha */
  .pview{padding:clamp(90px,11.5vw,176px) 0 clamp(80px,10vw,150px)}
  .pinfo{display:grid; grid-template-columns:repeat(12, minmax(0,1fr)); column-gap:24px; align-items:start; padding:0}
  .pinfo .pi-izq{grid-column:1 / span 4}
  .pinfo .pi-txt{grid-column:5 / span 8}
  .pinfo .pi-grande{font-family:var(--font-display); font-weight:400; font-size:clamp(25px,2.55vw,38px); line-height:1.13; letter-spacing:-.012em; color:var(--ink); margin:0}
  .pinfo .pi-dl{grid-template-columns:minmax(84px,auto) 1fr; gap:7px 22px; margin:6px 0 0; font-size:13px; line-height:1.45}
  .pinfo dt{font-size:13px; color:var(--muted); padding-top:0}
  .pview .pmeta{border-top:0; padding-top:0; margin-top:30px; gap:10px 14px; font-size:13px; color:var(--ink)}
  .pview .pill360, .pview .pill-otra{padding:8px 14px}
  @media(max-width:860px){
    .pinfo{display:block}
    .pinfo .pi-txt{margin-top:44px}
  }

  /* --- 4 · galeria de la ficha: escalonada, con aire, sin marcos ni rotulos */
  .shot{box-shadow:none; border-radius:0}
  .con-filo .shot, .con-filo.kcel .shot{box-shadow:inset 0 0 0 1px rgba(10,26,42,.09)}
  .pgal{padding-top:0}
  .pgal > .wrap{max-width:none; padding:0 24px}
  .pgal .shot .cap, .pgal .shot .idx, .pgal .shot::after{display:none}
  .pgal .row{gap:24px; margin-bottom:clamp(90px,12vw,190px); align-items:start}
  .pgal .row.full:nth-of-type(3n+2){width:60%; margin-left:auto}
  .pgal .row.full:nth-of-type(3n){width:68%}
  .pgal .row.pair{grid-template-columns:5fr 1.2fr 6fr}
  .pgal .row.pair > :nth-child(1){grid-column:1}
  .pgal .row.pair > :nth-child(2){grid-column:3; margin-top:11vw}
  .pgal .row.pair:nth-of-type(even){grid-template-columns:6.4fr 1.6fr 4fr}
  .pgal .row.pair:nth-of-type(even) > :nth-child(1){margin-top:9vw}
  .pgal .row.pair:nth-of-type(even) > :nth-child(2){margin-top:0}
  .pgal .row.trio{grid-template-columns:3fr 4fr 4fr}
  .pgal .row.trio > :nth-child(2){margin-top:7vw}
  .pgal .row.trio > :nth-child(3){margin-top:15vw}
  @media(max-width:900px){
    .pgal > .wrap{padding:0 16px}
    .pgal .row, .pgal .row.pair, .pgal .row.pair:nth-of-type(even), .pgal .row.trio{grid-template-columns:1fr !important; gap:16px; margin-bottom:16px; width:auto !important; margin-left:0 !important}
    .pgal .row > *{grid-column:auto !important; margin-top:0 !important}
  }
'''
i = h.rindex("</style>")
h = h[:i] + BLOQUE + h[i:]
p.write_text(h, encoding="utf-8")
print("ok")
