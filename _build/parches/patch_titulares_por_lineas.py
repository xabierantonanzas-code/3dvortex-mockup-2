#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Los titulares entran por LINEAS enteras, no palabra a palabra.

Con el escalonado por palabras, mientras duraba la animacion el titular parecia
cambiar de forma: primero media linea, luego una, luego dos... Ahora todas las
palabras de una misma linea suben a la vez y las lineas se siguen una a otra,
como en kononenkogroup.com. La linea de cada palabra se mide en pantalla.
Uso: python3 patch_titulares_por_lineas.py <sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "const mide = () =>" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

cambia('''function TW({ tag, cls, partes }) {''', '''function TW({ tag, cls, partes }) {
  // En que linea cae cada palabra solo se sabe una vez maquetado: se mide y se
  // apunta en --l, que es lo que usa el CSS para el retardo. Se repite si
  // cambia el ancho o cuando terminan de llegar las tipografias.
  const caja = useRef(null);
  useEffect(() => {
    const mide = () => {
      const el = caja.current;
      if (!el) return;
      let linea = -1, y = null;
      el.querySelectorAll('.w').forEach(w => {
        const t = w.getBoundingClientRect().top;
        if (y === null || Math.abs(t - y) > 6) { linea++; y = t; }
        if (w.firstChild && w.firstChild.style) w.firstChild.style.setProperty('--l', linea);
      });
    };
    mide();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(mide);
    window.addEventListener('resize', mide);
    return () => window.removeEventListener('resize', mide);
  });''')
cambia('''  return /*#__PURE__*/React.createElement(tag || "h2", {
    className: (cls ? cls + ' ' : '') + "pal reveal"
  }, hijos);''', '''  return /*#__PURE__*/React.createElement(tag || "h2", {
    ref: caja,
    className: (cls ? cls + ' ' : '') + "pal reveal"
  }, hijos);''')
p.write_text(s, encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
R = [("transition:transform 1.25s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--i,0) * 55ms)}",
      "transition:transform 1.2s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--l,0) * 130ms)}"),
     (".hero-img .hero-titulo .wi{transition-duration:1.4s; transition-delay:calc(.45s + var(--i,0) * 90ms)}",
      ".hero-img .hero-titulo .wi{transition-duration:1.4s; transition-delay:calc(.45s + var(--l,0) * 130ms)}"),
     (".hero-img .hero-titulo .l2 .wi{transition-delay:calc(.65s + var(--i,0) * 90ms)}",
      ".hero-img .hero-titulo .l2 .wi{transition-delay:calc(.62s + var(--l,0) * 130ms)}")]
for a, b in R:
    assert h.count(a) == 1, a[:50]
    h = h.replace(a, b)
assert "var(--i," not in h
p.write_text(h, encoding="utf-8")
print("ok")
