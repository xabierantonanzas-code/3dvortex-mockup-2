#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Portfolio de la portada (ref. kononenkogroup.com/work):
  - al pasar el raton por una foto, esa hace un mini zoom y las demas se apagan
  - al hacer scroll, cada foto se desliza un poco dentro de su marco
Requiere patch_movimiento.py. Uso: python3 patch_hover_paralaje.py <sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "useParalajeFotos" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

cambia("// ========== HOOKS ==========", '''// Cada foto del portfolio se desliza un poco dentro de su marco segun por donde
// va en la pantalla: --par vale -1 cuando asoma por abajo y 1 cuando se va
// por arriba. El CSS lo convierte en un desplazamiento de unos pocos puntos.
function useParalajeFotos(dep) {
  useEffect(() => {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let raf = 0;
    const pinta = () => {
      raf = 0;
      const alto = window.innerHeight;
      document.querySelectorAll('.kgrid .kcel .shot').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -80 || r.top > alto + 80) return;
        const v = ((r.top + r.height / 2) - alto / 2) / (alto / 2 + r.height / 2);
        el.style.setProperty('--par', Math.max(-1, Math.min(1, -v)).toFixed(3));
      });
    };
    const alMover = () => { if (!raf) raf = requestAnimationFrame(pinta); };
    pinta();
    window.addEventListener('scroll', alMover, { passive: true });
    window.addEventListener('resize', alMover);
    return () => {
      window.removeEventListener('scroll', alMover);
      window.removeEventListener('resize', alMover);
      if (raf) cancelAnimationFrame(raf);
    };
  }, [dep]);
}

// ========== HOOKS ==========''')
a = s.index("function HomeGallery() {")
b = s.index("  useReveal(filter);", a)
s = s[:b] + "  useReveal(filter);\n  useParalajeFotos(filter);" + s[b + len("  useReveal(filter);"):]
p.write_text(s, encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
ancla = "  /* Aspect ratio helpers */"
assert h.count(ancla) == 1
h = h.replace(ancla, '''  /* ===== Portfolio: deslizamiento al hacer scroll y foco al pasar el raton ===== */
  /* El <picture> lleva el deslizamiento; el <img> de dentro, la entrada y el zoom.
     Asi ninguno pisa al otro. Va ampliado un 9 % para que al moverse no asome el fondo. */
  .cluster .kgrid .shot > picture{display:block; width:100%; height:100%; transform:translateY(calc(var(--par,0) * 3.6%)) scale(1.09); will-change:transform}
  .cluster .kcel{transition:opacity .8s cubic-bezier(.4,0,.2,1)}
  /* Al pasar el raton: la foto se acerca despacio y las demas se apagan. La
     vuelta usa la misma curva, mas larga, para que no haya tiron al salir. */
  .cluster .kcel.reveal.in .shot > picture > img:not([style*="2.6"]){transition:transform 2.2s cubic-bezier(.25,.6,.3,1)}
  .cluster .kcel.reveal.in:hover .shot > picture > img:not([style*="2.6"]){transform:scale(1.085) !important; transition:transform 1.8s cubic-bezier(.25,.6,.3,1)}
  @media(hover:hover){
    .cluster .kgrid:has(.kcel:hover) .kcel:not(:hover){opacity:.1}
  }
  @media(prefers-reduced-motion:reduce){
    .cluster .kgrid .shot > picture{transform:none !important}
    .cluster .kcel.reveal.in:hover .shot > picture > img:not([style*="2.6"]){transform:none !important}
  }

''' + ancla)
p.write_text(h, encoding="utf-8")
print("ok")
