#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05-12-2026 · Tercer idioma: italiano, en /it/...

Anade el diccionario IT a app.js y hace que todo lo que antes distinguia
«aleman o ingles» entienda tres idiomas. Requiere haber pasado antes
patch_servicios.py. Uso: python3 patch_italiano.py <carpeta del sitio>
"""
import json, pathlib, subprocess, sys, tempfile
AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI))
from it_por_indice import IT, IT_NUEVAS

SITE = pathlib.Path(sys.argv[1])
p = SITE / "app.js"
s = p.read_text(encoding="utf-8")
assert "const IT = {" not in s, "ya aplicado"

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (viejo[:70], s.count(viejo))
    s = s.replace(viejo, nuevo)

# ---------------------------------------------------------------- diccionario
de_orig = list(json.load(open(AQUI / "de.json", encoding="utf-8")).keys())
a = s.index("const DE = {"); b = s.index("\n};", a) + 3
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
    f.write(s[a:b] + "\nprocess.stdout.write(JSON.stringify(Object.keys(DE)));")
claves = json.loads(subprocess.check_output(["node", f.name]).decode())

it = {}
for i, txt in IT.items():
    it[de_orig[i]] = txt
it.update(IT_NUEVAS)
faltan = [k for k in claves if k not in it]
sobran = [k for k in it if k not in claves]
assert not faltan, ("sin traducir", faltan)
for k in sobran:            # claves del DE original que ya no existen
    del it[k]
lineas = ",\n".join("  " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(it[k], ensure_ascii=False)
                    for k in claves)
bloque = ("\n\n// Italiano, 05-12-2026. Mismas claves que DE, en el mismo orden: si se anade\n"
          "// un texto a uno hay que anadirlo al otro.\n"
          "const IT = {\n" + lineas + "\n};")
s = s[:b] + bloque + s[b:]

# ---------------------------------------------------------------- t() e idioma
cambia("""function t(s) {
  if (LANG !== 'de' || s == null) return s;
  return DE[s] !== undefined ? DE[s] : s;
}""", """function t(s) {
  if (s == null) return s;
  const d = LANG === 'de' ? DE : LANG === 'it' ? IT : null;
  return d && d[s] !== undefined ? d[s] : s;
}

// Los idiomas con direccion propia son /de/... y /it/...; el ingles va sin prefijo.
const IDIOMAS = ['en', 'de', 'it'];
function idiomaDeRuta(p) {
  const m = /^\\/(de|it)(\\/|$)/.exec(p);
  return m ? m[1] : null;
}
// Las paginas legales no comparten nombre entre idiomas.
const LEGALES = {
  en: ['/legal', '/privacy'],
  de: ['/de/impressum', '/de/datenschutz'],
  it: ['/it/note-legali', '/it/protezione-dati']
};
function urlLegal(i) {
  return (LEGALES[LANG] || LEGALES.en)[i];
}""")

cambia("""    if (/^\\/de(\\/|$)/.test(location.pathname)) return 'de';
    const q = new URLSearchParams(location.search).get('lang');
    if (q === 'de' || q === 'en') return q;
    if (location.pathname !== '/') return 'en';
    const saved = localStorage.getItem('3dv-lang');
    if (saved === 'de' || saved === 'en') return saved;
    if ((navigator.language || '').toLowerCase().indexOf('de') === 0) return 'de';""",
"""    const r = idiomaDeRuta(location.pathname);
    if (r) return r;
    const q = new URLSearchParams(location.search).get('lang');
    if (IDIOMAS.indexOf(q) >= 0) return q;
    if (location.pathname !== '/') return 'en';
    const saved = localStorage.getItem('3dv-lang');
    if (IDIOMAS.indexOf(saved) >= 0) return saved;
    const nav = (navigator.language || '').toLowerCase();
    if (nav.indexOf('de') === 0) return 'de';
    if (nav.indexOf('it') === 0) return 'it';""")

cambia("""  return /^\\/de(\\/|$)/.test(location.pathname) ? '/de' : '';""",
       """  const r = idiomaDeRuta(location.pathname);
  return r ? '/' + r : '';""")
cambia("(?:\\/de)?", "(?:\\/(?:de|it))?", 4)
cambia("return r === '' || r === '/de' ||", "return r === '' || r === '/de' || r === '/it' ||")
cambia("""  const p = location.pathname.replace(/\\/+$/, '').replace(/^\\/de(?=\\/|$)/, '') || '/';
  const base = l === 'de' ? (p === '/' ? '/de' : '/de' + p) : p;""",
"""  const p = location.pathname.replace(/\\/+$/, '').replace(/^\\/(?:de|it)(?=\\/|$)/, '') || '/';
  const base = l === 'en' ? p : (p === '/' ? '/' + l : '/' + l + p);""")

# ---------------------------------------------------------------- selector
cambia("""["en", "de"].map((l, i) =>""", """IDIOMAS.map((l, i) =>""")
cambia("""hrefLang: l === 'de' ? 'de-CH' : 'en',""", """hrefLang: l === 'de' ? 'de-CH' : l === 'it' ? 'it-CH' : 'en',""")
cambia(""""aria-label": l === 'de' ? 'Auf Deutsch wechseln' : 'Switch to English'""",
       """"aria-label": l === 'de' ? 'Auf Deutsch wechseln' : l === 'it' ? "Passa all'italiano" : 'Switch to English'""")

# ---------------------------------------------------------------- legales
cambia("""prefijoIdioma() + (LANG === "de" ? "/datenschutz" : "/privacy")""", "urlLegal(1)", 2)
cambia("""prefijoIdioma() + (LANG === "de" ? "/impressum" : "/legal")""", "urlLegal(0)")

# ---------------------------------------------------------------- App
cambia("""      if (lang === 'de' && !/^\\/de(\\/|$)/.test(location.pathname)) {
        u.searchParams.set('lang', 'de');""",
"""      if (lang !== 'en' && idiomaDeRuta(location.pathname) !== lang) {
        u.searchParams.set('lang', lang);""")
cambia("""    const l = /^\\/de(\\/|$)/.test(path) ? 'de' : 'en';""",
       """    const l = idiomaDeRuta(path) || 'en';""")
cambia("""    if (lang === 'de' && location.pathname === '/') {
      const u = urlEnIdioma('de');""",
"""    if (lang !== 'en' && location.pathname === '/') {
      const u = urlEnIdioma(lang);""")
cambia("""(lang === 'de' ? ' 3D Vortex, Studio für Architekturvisualisierung in Zürich.' : ' 3D Vortex, architectural visualization studio in Zürich.')""",
       """(lang === 'de' ? ' 3D Vortex, Studio für Architekturvisualisierung in Zürich.' : lang === 'it' ? ' 3D Vortex, studio di visualizzazione architettonica a Zurigo.' : ' 3D Vortex, architectural visualization studio in Zürich.')""")
cambia(""" : `${p.cat} of ${p.title}${p.place ? ' in ' + p.place : ''} by 3D Vortex, architectural visualization studio in Zürich.`;""",
       """ : lang === 'it' ? `${t(p.cat)}: ${t(p.title)}${p.place ? ', ' + p.place : ''} — 3D Vortex, studio di visualizzazione architettonica a Zurigo.` : `${p.cat} of ${p.title}${p.place ? ' in ' + p.place : ''} by 3D Vortex, architectural visualization studio in Zürich.`;""")

# ---------------------------------------------------------------- Services
# En italiano el adjetivo va detras: «Rendering architettonici», no al reves.
cambia("""    a: "Architectural",
    b: "Renderings",""", """    a: "Architectural",
    b: "Renderings",
    it: ["Rendering", "architettonici"],""")
cambia("""    a: "AI",
    b: "Renderings",""", """    a: "AI",
    b: "Renderings",
    it: ["Rendering", "AI"],""")
cambia("""    a: "3D",
    b: "Printing",""", """    a: "3D",
    b: "Printing",
    it: ["Stampa", "3D"],""")
cambia("""t(s.a), " ", /*#__PURE__*/React.createElement("em", null, t(s.b))""",
       """LANG === 'it' ? s.it[0] : t(s.a), " ", /*#__PURE__*/React.createElement("em", null, LANG === 'it' ? s.it[1] : t(s.b))""")

p.write_text(s, encoding="utf-8")
print("ok ·", len(claves), "claves en IT")
