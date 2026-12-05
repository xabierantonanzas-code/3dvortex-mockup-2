#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Fuera las flechas de las filas de Servicios: no llevaban a
ningun sitio. Con ellas se va lo que hacia parecer la fila un enlace (el
cursor de mano y el desplazamiento al pasar el raton).
Uso: python3 patch_servicios_sin_flechas.py <carpeta del sitio>
"""
import pathlib, sys
SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"; s = p.read_text(encoding="utf-8")
a = '''  }, t(s.tag))), /*#__PURE__*/React.createElement("div", {
    className: "arr"
  }, "→")))));'''
assert s.count(a) == 1
p.write_text(s.replace(a, "  }, t(s.tag)))))));"), encoding="utf-8")
p = SITE / "_build" / "index.base.html"; h = p.read_text(encoding="utf-8")
R = [(".svc-row{display:grid; grid-template-columns:80px 1fr 1.5fr 200px; gap:32px; align-items:center; padding:32px 0; border-top:1px solid var(--line); cursor:pointer; transition:padding .3s}",
      ".svc-row{display:grid; grid-template-columns:80px 1fr 1.5fr; gap:32px; align-items:center; padding:32px 0; border-top:1px solid var(--line)}"),
     ("  .svc-row:hover{padding-left:12px}\n", "")]
for x, y in R:
    assert h.count(x) == 1, x[:40]; h = h.replace(x, y)
p.write_text(h, encoding="utf-8")
print("ok")
