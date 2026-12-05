#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Movimiento de la pagina, a la manera de kononenkogroup.com:
  - scroll con inercia (solo con raton o trackpad; nunca en tactil ni con
    «reducir movimiento»)
  - titulares que entran palabra a palabra desde detras de una mascara
  - fotos del portfolio que se descubren de arriba abajo mientras se asientan
  - la imagen de cabecera entra con un zoom lento y se desplaza mas despacio
    que la pagina
Requiere patch_portada.py y patch_portfolio_kononenko.py.
Uso: python3 patch_movimiento.py <carpeta del sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "function TW(" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

# ------------------------------------------------------------ piezas nuevas
cambia("// ========== HOOKS ==========", r'''// ========== MOVIMIENTO (ref. kononenkogroup.com) ==========
// Titular que entra palabra a palabra desde detras de una mascara. `partes`
// es una lista de textos; un par ["em", texto] lo envuelve en esa etiqueta.
// Se trocea al pintar, dentro de React, para que el cambio de idioma no se
// encuentre con un DOM que no reconoce.
function TW({ tag, cls, partes }) {
  // Primero una lista plana de palabras y espacios; luego, lo que va pegado
  // sin espacio aunque venga de partes distintas («intentional» + «.») se
  // agrupa para que el salto de linea no pueda caer en medio.
  const fichas = [];
  partes.forEach(p => {
    const et = Array.isArray(p) ? p[0] : null;
    String(Array.isArray(p) ? p[1] : p).split(/(\s+)/).forEach(w => {
      if (w === '') return;
      fichas.push(/^\s+$/.test(w) ? null : { w, et });
    });
  });
  let i = 0;
  const palabra = (f, k) => {
    const caja = /*#__PURE__*/React.createElement("span", { className: "w", key: k },
      /*#__PURE__*/React.createElement("span", { className: "wi", style: { "--i": i++ } }, f.w));
    return f.et ? /*#__PURE__*/React.createElement(f.et, { key: k }, caja) : caja;
  };
  const hijos = [];
  let grupo = [];
  const cierra = k => {
    if (!grupo.length) return;
    hijos.push(grupo.length === 1 ? palabra(grupo[0], 'g' + k)
      : /*#__PURE__*/React.createElement("span", { className: "nb", key: 'g' + k }, grupo.map((f, j) => palabra(f, j))));
    grupo = [];
  };
  fichas.forEach((f, k) => { if (f) grupo.push(f); else { cierra(k); hijos.push(' '); } });
  cierra('fin');
  return /*#__PURE__*/React.createElement(tag || "h2", {
    className: (cls ? cls + ' ' : '') + "pal reveal"
  }, hijos);
}

// Scroll con inercia: la rueda fija un destino y la pagina lo alcanza poco a
// poco. Solo con puntero fino; se aparta si hay un visor abierto, si el raton
// esta sobre algo con scroll propio o si otro codigo mueve la pagina.
function useScrollSuave() {
  useEffect(() => {
    const mm = q => window.matchMedia && matchMedia(q).matches;
    if (!mm('(hover: hover) and (pointer: fine)') || mm('(prefers-reduced-motion: reduce)')) return;
    let destino = 0, actual = 0, ultimo = 0, raf = 0, activo = false;
    const tope = () => document.documentElement.scrollHeight - window.innerHeight;
    const conScrollPropio = el => {
      if (document.body.style.overflow === 'hidden') return true;
      for (let n = el; n && n.nodeType === 1 && n !== document.body; n = n.parentElement) {
        if (n.classList.contains('pano-ov') || n.classList.contains('pnlm-container')) return true;
        const o = getComputedStyle(n).overflowY;
        if ((o === 'auto' || o === 'scroll') && n.scrollHeight > n.clientHeight + 1) return true;
      }
      return false;
    };
    const parar = () => { if (activo) { cancelAnimationFrame(raf); activo = false; } };
    const paso = () => {
      // Alguien mas ha movido la pagina (un enlace, el teclado, la barra): se cede.
      if (Math.abs(window.scrollY - ultimo) > 3) { activo = false; return; }
      actual += (destino - actual) * 0.1;
      if (Math.abs(destino - actual) < 0.5) actual = destino;
      window.scrollTo(0, actual);
      ultimo = window.scrollY;
      if (actual === destino) { activo = false; return; }
      raf = requestAnimationFrame(paso);
    };
    const rueda = e => {
      if (e.ctrlKey || e.metaKey || e.defaultPrevented) return;
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY) || conScrollPropio(e.target)) return;
      e.preventDefault();
      if (!activo) actual = destino = ultimo = window.scrollY;
      const d = e.deltaMode === 1 ? e.deltaY * 32 : e.deltaMode === 2 ? e.deltaY * window.innerHeight : e.deltaY;
      destino = Math.max(0, Math.min(tope(), destino + d));
      if (!activo) { activo = true; raf = requestAnimationFrame(paso); }
    };
    window.addEventListener('wheel', rueda, { passive: false });
    window.addEventListener('keydown', parar);
    window.addEventListener('mousedown', parar);
    return () => {
      parar();
      window.removeEventListener('wheel', rueda);
      window.removeEventListener('keydown', parar);
      window.removeEventListener('mousedown', parar);
    };
  }, []);
}

// La imagen de cabecera baja mas despacio que la pagina.
function useParalaje(ref, factor) {
  useEffect(() => {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let raf = 0;
    const pinta = () => {
      raf = 0;
      const el = ref.current;
      if (el && window.scrollY < window.innerHeight * 1.2) el.style.setProperty('--py', (window.scrollY * factor).toFixed(1) + 'px');
    };
    const alMover = () => { if (!raf) raf = requestAnimationFrame(pinta); };
    window.addEventListener('scroll', alMover, { passive: true });
    return () => { window.removeEventListener('scroll', alMover); if (raf) cancelAnimationFrame(raf); };
  }, []);
}

// ========== HOOKS ==========''')

# ------------------------------------------------------------ donde se usan
cambia("  useEnlacesInternos();", "  useEnlacesInternos();\n  useScrollSuave();")
cambia('''  return /*#__PURE__*/React.createElement("a", {
    className: "hero-img",''', '''  const marco = useRef(null);
  useParalaje(marco, 0.18);
  return /*#__PURE__*/React.createElement("a", {
    ref: marco,
    className: "hero-img",''')

cambia('''/*#__PURE__*/React.createElement("h1", {
    className: "reveal"
  }, a, /*#__PURE__*/React.createElement("strong", null, b), c)''',
       '''/*#__PURE__*/React.createElement(TW, { tag: "h1", partes: [a, ["strong", b], c] })''')
cambia('''/*#__PURE__*/React.createElement("h2", {
    className: "reveal"
  }, t("Three ways we "), /*#__PURE__*/React.createElement("em", null, t("render")), t(" your practice."))''',
       '''/*#__PURE__*/React.createElement(TW, { partes: [t("Three ways we "), ["em", t("render")], t(" your practice.")] })''')
cambia('''/*#__PURE__*/React.createElement("h2", null, t("Step "), /*#__PURE__*/React.createElement("em", null, t("inside")), t(" the render."))''',
       '''/*#__PURE__*/React.createElement(TW, { partes: [t("Step "), ["em", t("inside")], t(" the render.")] })''')
cambia('''/*#__PURE__*/React.createElement("h2", null, t("A studio of architects, engineers & "), /*#__PURE__*/React.createElement("em", null, t("image‑makers")), ".")''',
       '''/*#__PURE__*/React.createElement(TW, { partes: [t("A studio of architects, engineers & "), ["em", t("image‑makers")], "."] })''')
cambia('''/*#__PURE__*/React.createElement("h2", null, t("Let's "), /*#__PURE__*/React.createElement("em", null, t("render")), t(" the building you're about to build."))''',
       '''/*#__PURE__*/React.createElement(TW, { partes: [t("Let's "), ["em", t("render")], t(" the building you're about to build.")] })''')
cambia('''/*#__PURE__*/React.createElement("h3", null, t("Interested in starting a project? Feel free to "), /*#__PURE__*/React.createElement("em", null, t("contact us")), t(" for more information."))''',
       '''/*#__PURE__*/React.createElement(TW, { tag: "h3", partes: [t("Interested in starting a project? Feel free to "), ["em", t("contact us")], t(" for more information.")] })''')
p.write_text(s, encoding="utf-8")

# ------------------------------------------------------------ estilos
p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
ancla = "  /* Aspect ratio helpers */"
assert h.count(ancla) == 1 and "MOVIMIENTO" not in h
h = h.replace(ancla, '''  /* ===== MOVIMIENTO (ref. kononenkogroup.com), 05-12-2026 ===== */
  /* Titulares: cada palabra sube desde detras de su mascara, una tras otra. */
  .pal.reveal{opacity:1; transform:none}
  .pal .w{display:inline-block; overflow:hidden; vertical-align:top; padding:0 .07em .16em 0; margin:0 -.07em -.16em 0}
  .pal .wi{display:inline-block; transform:translateY(125%); transition:transform 1.25s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--i,0) * 55ms)}
  .pal.in .wi{transform:none}
  .pal .nb{white-space:nowrap}
  /* Fotos del portfolio: se descubren de arriba abajo mientras se asientan. */
  .cluster .kcel.reveal{opacity:1; transform:none}
  .cluster .kcel.reveal .shot{clip-path:inset(0 0 100% 0); transition:clip-path 1.35s cubic-bezier(.19,1,.22,1)}
  .cluster .kcel.reveal.in .shot{clip-path:inset(0 0 0 0)}
  /* !important: la tarjeta pone transform en el propio <img> (style), y sin esto gana. Las de zoom fijo (2.6) se dejan. */
  .cluster .kcel.reveal .shot > picture > img:not([style*="2.6"]){transform:scale(1.16) !important}
  .cluster .kcel.reveal.in .shot > picture > img:not([style*="2.6"]){transform:none !important; transition:transform 1.9s cubic-bezier(.19,1,.22,1)}
  .cluster .kcel.reveal .kpie{opacity:0; transform:translateY(8px); transition:opacity .9s .55s, transform .9s .55s cubic-bezier(.19,1,.22,1)}
  .cluster .kcel.reveal.in .kpie{opacity:1; transform:none}
  /* El resto de bloques: el mismo gesto, mas largo y con mas recorrido. */
  .reveal{transform:translateY(34px); transition:opacity 1.2s cubic-bezier(.19,1,.22,1), transform 1.2s cubic-bezier(.19,1,.22,1)}
  /* Cabecera: aparece, hace un mini zoom y baja mas despacio que la pagina. */
  .hero-img picture{transform:translateY(var(--py,0px)); will-change:transform}
  .hero-img img{animation:heroAparece 1.6s cubic-bezier(.19,1,.22,1) both, heroZoom 20s cubic-bezier(.25,.6,.3,1) both}
  /* Mini zoom: la foto se acerca muy despacio durante veinte segundos y se queda. */
  @keyframes heroAparece{from{opacity:0} to{opacity:1}}
  @keyframes heroZoom{from{transform:scale(1)} to{transform:scale(1.09)}}
  .hero-img .pie{animation:heroPie 1.2s 1s both}
  @keyframes heroPie{from{opacity:0; transform:translateY(10px)} to{opacity:1; transform:none}}
  @media(prefers-reduced-motion:reduce){
    .pal .wi, .reveal{transform:none !important; transition:none !important}
    .cluster .kcel.reveal .shot{clip-path:none !important}
    .cluster .kcel.reveal .shot img{transform:none !important}
    .cluster .kcel.reveal .kpie{opacity:1 !important; transform:none !important}
    .hero-img img, .hero-img .pie{animation:none !important; transform:none !important}
  }

''' + ancla)
p.write_text(h, encoding="utf-8")
print("ok")
