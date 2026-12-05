#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Solo los servicios que 3D Vortex ofrece de verdad.

Quita «Digitalization & Drafting» (tarjeta 04 de Services), y del carrusel
«Technical Drafting», «CAD Restoration» y los tres rotulos que no eran
servicios. Corrige pie, descripcion y datos estructurados.
Uso: python3 patch_servicios.py <carpeta del sitio>
"""
import pathlib, re, sys
SITE = pathlib.Path(sys.argv[1])

def cambia(s, viejo, nuevo, n=1):
    assert s.count(viejo) == n, (viejo[:60], s.count(viejo))
    return s.replace(viejo, nuevo)

p = SITE / "app.js"
s = p.read_text(encoding="utf-8")

# --- carrusel
s = cambia(s,
  '["Photoreal Rendering", "AI Visualization", "3D Printing", "Technical Drafting", "CAD Restoration", "Mood Frames", "Developer Presentations", "Architectural Dreaming"]',
  '["Photoreal Rendering", "AI Visualization", "3D Printing", "360° Virtual Tour", "Competition Visualization", "Real Estate Visualization"]')

s = cambia(s, '''    className: "track"
  }, /*#__PURE__*/React.createElement(Row, null), /*#__PURE__*/React.createElement(Row, null)));''',
'''    className: "track",
    // Seis rotulos en vez de ocho: se repiten cuatro veces para que la cinta no
    // deje hueco en pantallas anchas, y 72 s mantienen la velocidad de antes.
    style: { animationDuration: "72s" }
  }, /*#__PURE__*/React.createElement(Row, null), /*#__PURE__*/React.createElement(Row, null), /*#__PURE__*/React.createElement(Row, null), /*#__PURE__*/React.createElement(Row, null)));''')

# --- tarjeta 04 de Services
a = s.index('  }, {\n    n: "04",')
b = s.index('  }];', a)
assert 'Digitalization' in s[a:b]
s = s[:a] + s[b:]
s = cambia(s, 't("Four ways we ")', 't("Three ways we ")')
s = cambia(s, 's.n, " / 04")', 's.n, " / 03")')

# --- pie y descripcion
PIE_V = "Architectural visualization, AI rendering, 3D printing and technical drafting for architectural studios."
PIE_N = "Architectural visualization, AI rendering, 3D printing and 360° virtual tours for architectural studios."
DESC_V = "Architectural visualization studio in Zürich: photoreal renderings, AI visualization, 3D-printed models, 360° virtual tours and technical drafting."
DESC_N = "Architectural visualization studio in Zürich: photoreal renderings, AI visualization, 3D-printed models and 360° virtual tours."
s = cambia(s, 't("' + PIE_V + '")', 't("' + PIE_N + '")')
s = cambia(s, "t('" + DESC_V + "')", "t('" + DESC_N + "')")

# --- diccionario aleman: fuera lo que ya no se usa, dentro lo nuevo
def quita_clave(s, clave):
    m = re.search(r'\n  ' + re.escape('"' + clave + '"') + r': "(?:[^"\\]|\\.)*",?', s)
    assert m, clave
    return s[:m.start()] + s[m.end():]
for k in ["Technical Drafting", "CAD Restoration", "Mood Frames", "Developer Presentations",
          "Architectural Dreaming", "Digitalization", "& Drafting",
          "Analog to digital. Hand‑drawn plans become pristine CAD. Precise technical drafting for architecture and engineering.",
          "CAD · Restoration · Precision"]:
    s = quita_clave(s, k)
s = cambia(s, '"Four ways we ": "Vier Wege, wie wir Ihr Büro "', '"Three ways we ": "Drei Wege, wie wir Ihr Büro "')
s = cambia(s, '"' + PIE_V + '": "Architekturvisualisierung, KI-Rendering, 3D-Druck und technisches Zeichnen für Architekturbüros."',
              '"' + PIE_N + '": "Architekturvisualisierung, KI-Rendering, 3D-Druck und 360° Virtual Tours für Architekturbüros."')
s = cambia(s, '"' + DESC_V + '": "Studio für Architekturvisualisierung in Zürich: fotorealistische Renderings, KI-Visualisierung, 3D-Druckmodelle, 360°-Rundgänge und technisches Zeichnen."',
              '"' + DESC_N + '": "Studio für Architekturvisualisierung in Zürich: fotorealistische Renderings, KI-Visualisierung, 3D-Druckmodelle und 360° Virtual Tours."')
s = cambia(s, 'const DE = {\n',
  'const DE = {\n  // carrusel solo con servicios reales, 05-12-2026\n'
  '  "Competition Visualization": "Wettbewerbs-Visualisierung",\n'
  '  "Real Estate Visualization": "Immobilien-Visualisierung",\n')
p.write_text(s, encoding="utf-8")

# --- plantilla: descripcion y datos estructurados
p = SITE / "_build" / "index.base.html"
h = p.read_text(encoding="utf-8")
h = h.replace(DESC_V, DESC_N)
h = cambia(h, "3D-printed architectural models, 360° virtual tours and technical drafting.",
              "3D-printed architectural models and 360° virtual tours.")
m = re.search(r',\s*\n\s*\{ "@type": "Offer", "itemOffered": \{ "@type": "Service", "name": "Plan digitization and technical drafting" \}\}', h)
assert m
h = h[:m.start()] + h[m.end():]
assert "drafting" not in h.lower()
p.write_text(h, encoding="utf-8")
print("ok")
