#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Los titulares daban un brinco al aparecer: la animacion empezaba
con el titular asomando 18 px por abajo y con una curva que hace casi todo el
recorrido en el primer cuarto de segundo, asi que al llegar a la vista solo se
veia el final, a tirones. Ahora esperan a estar bien dentro de la pantalla y
suben con una curva mas pareja. Uso: python3 patch_titulares_suaves.py <sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
viejo = '''    const els = document.querySelectorAll(".reveal:not(.in)");
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    }, {
      threshold: .08
    });
    els.forEach(el => io.observe(el));
    return () => io.disconnect();'''
nuevo = '''    const els = document.querySelectorAll(".reveal:not(.in)");
    const alVer = io => entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    };
    const io = new IntersectionObserver(e => alVer(io)(e), {
      threshold: .08
    });
    // Los titulares que entran palabra a palabra esperan a estar bien dentro
    // de la pantalla: si arrancan asomando por abajo, cuando se llega a
    // mirarlos la animacion ya va por el final y parece un tiron.
    const ioPal = new IntersectionObserver(e => alVer(ioPal)(e), {
      threshold: .55,
      rootMargin: "0px 0px -9% 0px"
    });
    els.forEach(el => (el.classList.contains("pal") ? ioPal : io).observe(el));
    return () => { io.disconnect(); ioPal.disconnect(); };'''
assert s.count(viejo) == 1
p.write_text(s.replace(viejo, nuevo), encoding="utf-8")

p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
a = "  .pal .wi{display:inline-block; transform:translateY(112%); transition:transform 1.15s cubic-bezier(.19,1,.22,1); transition-delay:calc(var(--i,0) * 38ms); will-change:transform}"
b = "  .pal .wi{display:inline-block; transform:translateY(108%); transition:transform 1.25s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--i,0) * 55ms)}"
assert h.count(a) == 1
p.write_text(h.replace(a, b), encoding="utf-8")
print("ok")
