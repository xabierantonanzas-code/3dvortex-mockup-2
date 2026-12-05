# -*- coding: utf-8 -*-
"""Titulares con las lineas fijas + zooms mas discretos (05-12-2026, noche).

Xabi sigue viendo los titulares pasar «de mas lineas a menos» de golpe. En
Chrome no se reproduce (la maqueta no cambia ni un pixel de principio a fin),
asi que se quita de raiz lo unico que podia variar: quien decide los saltos de
linea. Antes los decidia el navegador (text-wrap:balance sobre palabras en
inline-block); ahora los calcula la pagina, una vez cargada la tipografia, y
cada linea es un bloque que no puede partirse. Hasta entonces el titular no se
ve. La animacion pasa a ser por lineas enteras.

De paso: los zooms de las fotos (entrada, raton y cabecera) a menos de la mitad.
"""
import pathlib, re, os
R = pathlib.Path(os.environ.get("SITE", "."))

def cambia(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70])
    return s.replace(a, b)

# ------------------------------------------------------------------ app.js
p = R / "app.js"; s = p.read_text(encoding="utf-8")
ini = s.index("function TW({ tag, cls, partes }) {")
fin = s.index("// Scroll con inercia:")
TW = r'''function TW({ tag, cls, partes }) {
  // Los saltos de linea los decide la pagina, no el navegador: se miden las
  // palabras con la tipografia ya cargada, se reparten en lineas y cada linea
  // se pinta como un bloque que no puede partirse. Hasta entonces el titular
  // no se ve. Asi lo que aparece es, desde el primer fotograma, lo definitivo.
  const caja = useRef(null);
  const [reparto, setReparto] = useState(null);
  // Palabras y espacios; lo que va pegado sin espacio aunque venga de partes
  // distintas («intentional» + «.») forma una unidad que no se separa.
  const unidades = [];
  let g = [];
  partes.forEach(p => {
    const et = Array.isArray(p) ? p[0] : null;
    String(Array.isArray(p) ? p[1] : p).split(/(\s+)/).forEach(w => {
      if (w === '') return;
      if (/^\s+$/.test(w)) { if (g.length) { unidades.push(g); g = []; } }
      else g.push({ w, et });
    });
  });
  if (g.length) unidades.push(g);
  const clave = unidades.map(u => u.map(f => (f.et || '') + ':' + f.w).join('')).join(' ');
  const equilibra = (tag || 'h2') !== 'p';
  React.useLayoutEffect(() => {
    let vivo = true, raf = 0;
    const reparte = () => {
      const el = caja.current;
      if (!vivo || !el) return;
      const W = el.clientWidth;
      if (!(W > 0)) return;
      // Regla de medir: fuera del flujo, invisible, y se quita al momento.
      const m = document.createElement('span');
      m.setAttribute('aria-hidden', 'true');
      m.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden;white-space:nowrap;pointer-events:none';
      const cajas = unidades.map(u => {
        const c = document.createElement('span');
        c.style.display = 'inline-block';
        u.forEach(f => {
          const n = f.et ? document.createElement(f.et) : document.createTextNode(f.w);
          if (f.et) n.textContent = f.w;
          c.appendChild(n);
        });
        m.appendChild(c);
        return c;
      });
      const hueco = document.createElement('span');
      hueco.style.cssText = 'display:inline-block;white-space:pre';
      hueco.textContent = ' ';
      m.appendChild(hueco);
      el.appendChild(m);
      const a = cajas.map(c => c.getBoundingClientRect().width);
      const e = hueco.getBoundingClientRect().width;
      el.removeChild(m);
      const parte = w => {
        const L = [[]];
        let x = 0;
        a.forEach((v, i) => {
          const fila = L[L.length - 1];
          const nx = fila.length ? x + e + v : v;
          if (fila.length && nx > w + .5) { L.push([i]); x = v; }
          else { fila.push(i); x = nx; }
        });
        return L;
      };
      let L = parte(W);
      // Titulares de pocas lineas: mismas lineas, pero de largo parecido.
      if (equilibra && L.length > 1 && L.length <= 4) {
        let lo = Math.max.apply(null, a), hi = W;
        for (let k = 0; k < 18 && hi - lo > .5; k++) {
          const mid = (lo + hi) / 2;
          if (parte(mid).length <= L.length) hi = mid; else lo = mid;
        }
        L = parte(hi);
      }
      const firma = clave + '|' + JSON.stringify(L);
      setReparto(r => (r && r.firma === firma) ? r : { clave, firma, L });
    };
    const pronto = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(reparte); };
    if (FUENTES_YA) reparte(); else FUENTES_LISTAS.then(reparte);
    window.addEventListener('resize', pronto);
    if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', pronto);
    return () => {
      vivo = false; cancelAnimationFrame(raf);
      window.removeEventListener('resize', pronto);
      if (document.fonts && document.fonts.removeEventListener) document.fonts.removeEventListener('loadingdone', pronto);
    };
  }, [clave]);
  const unidad = (u, k) => u.map((f, j) => f.et
    ? /*#__PURE__*/React.createElement(f.et, { key: k + '-' + j }, f.w)
    : /*#__PURE__*/React.createElement(React.Fragment, { key: k + '-' + j }, f.w));
  const seguido = idx => {
    const out = [];
    idx.forEach((i, n) => { if (n) out.push(' '); out.push(unidad(unidades[i], i)); });
    return out;
  };
  const listo = reparto && reparto.clave === clave;
  const clase = (cls ? cls + ' ' : '') + "pal reveal";
  if (!listo) {
    return /*#__PURE__*/React.createElement(tag || "h2", {
      ref: caja, className: clase, style: { visibility: 'hidden' }
    }, seguido(unidades.map((u, i) => i)));
  }
  const hijos = [];
  reparto.L.forEach((fila, n) => {
    if (n) hijos.push(' ');
    hijos.push(/*#__PURE__*/React.createElement("span", { className: "ln", key: 'l' + n },
      /*#__PURE__*/React.createElement("span", { className: "li", style: { "--l": n } }, seguido(fila))));
  });
  return /*#__PURE__*/React.createElement(tag || "h2", { ref: caja, className: clase }, hijos);
}

'''
s = s[:ini] + TW + s[fin:]

s = cambia(s, '''    return Promise.race([pide, new Promise(r => setTimeout(r, 3000))]).catch(() => {});
  } catch (e) { return Promise.resolve(); }
})();
''', '''    return Promise.race([pide, new Promise(r => setTimeout(r, 3000))]).catch(() => {});
  } catch (e) { return Promise.resolve(); }
})();
let FUENTES_YA = false;
FUENTES_LISTAS.then(() => { FUENTES_YA = true; });
// Marca para el CSS: sin ella (pagina servida, script aun sin arrancar) las
// lineas de los titulares se comportan como texto corrido.
try { document.documentElement.classList.add('js'); } catch (e) {}
''')

# Un titular solo se descubre cuando ya tiene sus lineas puestas.
s = cambia(s, '''    const els = document.querySelectorAll(".reveal:not(.in)");
    const alVer = io => entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    };''', '''    const els = document.querySelectorAll(".reveal:not(.in)");
    const descubre = el => {
      if (!el.isConnected) return;
      if (el.classList.contains("pal")) {
        if (!el.querySelector(".ln")) { requestAnimationFrame(() => descubre(el)); return; }
        void el.offsetHeight;   // que el estado de partida quede pintado antes de moverlo
      }
      el.classList.add("in");
    };
    const alVer = io => entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          descubre(e.target);
          io.unobserve(e.target);
        }
      });
    };''')
s = cambia(s, '''FUENTES_LISTAS.then(() => el.classList.add("in"));''', '''FUENTES_LISTAS.then(() => descubre(el));''')
p.write_text(s, encoding="utf-8")

# ------------------------------------------------------------------ CSS
h = R / "_build/index.base.html"; t = h.read_text(encoding="utf-8")
t = cambia(t, '''  .pal .w{display:inline-block; overflow:hidden; vertical-align:top; padding:0 .07em .16em 0; margin:0 -.07em -.16em 0}
  .pal .wi{display:inline-block; transform:translateY(125%); transition:transform 1.2s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--l,0) * 130ms)}
  .pal.in .wi{transform:none}
  .pal .nb{white-space:nowrap}''', '''  /* Lineas fijas: las reparte la pagina (TW) y ninguna puede partirse. */
  .pal{text-wrap:wrap !important}
  .pal .ln{display:block; overflow:hidden; white-space:nowrap; padding:0 .07em .16em 0; margin:0 -.07em -.16em 0}
  .pal .li{display:block; transform:translateY(118%); transition:transform 1.2s cubic-bezier(.33,.9,.3,1); transition-delay:calc(var(--l,0) * 130ms)}
  .pal.in .li{transform:none}
  html:not(.js) .pal .ln, html:not(.js) .pal .li{display:inline; white-space:normal; padding:0; margin:0}''')
t = cambia(t, ".pal .wi, .reveal{transform:none !important; transition:none !important}", ".pal .li, .reveal{transform:none !important; transition:none !important}")
t = cambia(t, ".hero-img .hero-titulo .wi{transition-duration", ".hero-img .hero-titulo .li{transition-duration")
t = cambia(t, ".hero-img .hero-titulo .l2 .wi{transition-delay", ".hero-img .hero-titulo .l2 .li{transition-delay")
assert ".wi{" not in t and ".wi," not in t
# zooms mas discretos
t = cambia(t, 'img:not([style*="2.6"]){transform:scale(1.16) !important}', 'img:not([style*="2.6"]){transform:scale(1.06) !important}')
t = cambia(t, 'img:not([style*="2.6"]){transform:scale(1.085) !important; transition:transform 1.8s', 'img:not([style*="2.6"]){transform:scale(1.03) !important; transition:transform 2.2s')
t = cambia(t, "to{transform:scale(1.09)}}", "to{transform:scale(1.04)}}")
t = cambia(t, ".shot:hover img{transform:scale(1.025)}", ".shot:hover img{transform:scale(1.015)}")
t = cambia(t, '.shot:hover img[style*="scale(2.6)"]{transform:scale(2.72) !important}', '.shot:hover img[style*="scale(2.6)"]{transform:scale(2.65) !important}')
h.write_text(t, encoding="utf-8")
print("ok")
