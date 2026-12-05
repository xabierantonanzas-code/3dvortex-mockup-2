#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · La imagen de cabecera ocupa la pantalla entera y lleva el nombre
del estudio encima, abajo a la izquierda, entrando palabra a palabra (ref.
kononenkogroup.com). Requiere patch_movimiento.py.
Uso: python3 patch_hero_completo.py <carpeta del sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "hero-titulo" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

cambia('''  }), /*#__PURE__*/React.createElement("span", {
    className: "pie"
  }, rotulo));''', '''  }), /*#__PURE__*/React.createElement("span", {
    className: "hero-titulo"
  }, /*#__PURE__*/React.createElement(TW, { tag: "span", cls: "l1", partes: ["3D Vortex"] }),
     /*#__PURE__*/React.createElement(TW, { tag: "span", cls: "l2", partes: [t("Architectural Visualization")] })),
  /*#__PURE__*/React.createElement("span", {
    className: "pie"
  }, rotulo));''')
cambia('  "Competition Visualization": "Wettbewerbs-Visualisierung",',
       '  "Architectural Visualization": "Architekturvisualisierung",\n  "Competition Visualization": "Wettbewerbs-Visualisierung",')
cambia('  "Competition Visualization": "Visualizzazione per concorso",',
       '  "Architectural Visualization": "Visualizzazione architettonica",\n  "Competition Visualization": "Visualizzazione per concorso",')
# Lo de la cabecera se descubre sin esperar al observador (requiere patch_titulares_fuentes.py)
if 'el.closest(".hero-img")' not in s and 'els.forEach(el => (el.classList.contains("pal") ? ioPal : io).observe(el));' in s:
    s = s.replace('els.forEach(el => (el.classList.contains("pal") ? ioPal : io).observe(el));',
      '''els.forEach(el => {
      if (el.closest(".hero-img")) FUENTES_LISTAS.then(() => el.classList.add("in"));
      else (el.classList.contains("pal") ? ioPal : io).observe(el);
    });''')
p.write_text(s, encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
ancla = "  /* Aspect ratio helpers */"
assert h.count(ancla) == 1
h = h.replace(ancla, '''  /* ===== Cabecera a pantalla completa con el nombre encima, 05-12-2026 ===== */
  .hero-img{height:calc(100vh - 85px); height:calc(100svh - 85px); min-height:420px}
  .hero-img::after{height:30%; background:linear-gradient(0deg, rgba(8,18,30,.5), rgba(8,18,30,.12) 60%, rgba(8,18,30,0))}
  .hero-img .hero-titulo{position:absolute; z-index:1; left:max(48px, calc((100vw - 1400px) / 2 + 48px)); right:48px; bottom:clamp(26px,3vw,40px); color:#fff; line-height:1.08; letter-spacing:-.01em; font-size:clamp(20px,2.1vw,30px)}
  .hero-img .hero-titulo .l1, .hero-img .hero-titulo .l2{display:block}
  .hero-img .hero-titulo .l1{font-weight:300}
  .hero-img .hero-titulo .l2{font-family:var(--font-display); font-weight:400}
  .hero-img .hero-titulo .wi{transition-duration:1.4s; transition-delay:calc(.45s + var(--i,0) * 90ms)}
  .hero-img .hero-titulo .l2 .wi{transition-delay:calc(.65s + var(--i,0) * 90ms)}
  .hero-img .pie{left:auto; right:max(48px, calc((100vw - 1400px) / 2 + 48px)); bottom:clamp(30px,3.2vw,44px); text-align:right}
  @media(max-width:720px){
    .hero-img{height:calc(100svh - 85px)}
    .hero-img .hero-titulo{left:20px; right:20px; bottom:46px; font-size:20px}
    .hero-img .pie{right:auto; left:20px; bottom:22px; text-align:left}
  }

''' + ancla)
p.write_text(h, encoding="utf-8")
print("ok")
