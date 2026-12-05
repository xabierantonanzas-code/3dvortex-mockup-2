# Cómo se regenera el sitio

Esta carpeta **no se publica** (está en `.vercelignore`). Contiene la plantilla y
los tres scripts que generan las páginas. Hay que volver a ejecutarlos **cada vez
que cambie el contenido** de `app.js` (proyectos, textos, traducciones).

## Qué hace cada uno

| archivo | qué genera |
|---|---|
| `index.base.html` | La plantilla. **Es el archivo que hay que editar** si se toca la cabecera o el CSS; `index.html` de la raíz es salida, no fuente. |
| `prerender.py` | Las 54 páginas de portada, tour y proyectos, en los tres idiomas (en, de, it). |
| `gen_legal.py` | Las 6 páginas legales (`/legal`, `/privacy`, `/de/impressum`, `/de/datenschutz`, `/it/note-legali`, `/it/protezione-dati`). |
| `gen_config.py` | `sitemap.xml`, `vercel.json`, `robots.txt`, `404.html`, `.vercelignore`. |

## El orden importa

```
python3 prerender.py     # primero: borra y rehace work/, tour/ y sus copias en de/ e it/
python3 gen_legal.py     # después: las legales viven dentro de de/ e it/
python3 gen_config.py    # al final: el sitemap cuenta los archivos que existen
```

Los tres trabajan sobre la carpeta que contiene a `_build` (o la que diga la
variable `SITE`). `prerender.py` necesita Playwright y el sitio servido en
`http://127.0.0.1:8123` (`python3 -m http.server 8123` desde la raíz; se cambia
con la variable `LOCAL`), porque lee
el título y la descripción **de la propia aplicación** en vez de duplicar esa
lógica. Así no puede haber dos sitios que se contradigan.

## Al lanzar en 3dvortex.ch

En `prerender.py`, poner `PRUEBAS = SITIO` y volver a generar. Eso hace que
`og:url` y las imágenes de vista previa dejen de apuntar al dominio de Vercel.

## Idiomas (desde el 05-12-2026: inglés, alemán, italiano)

Los textos se escriben en inglés en `app.js` y se traducen con dos diccionarios,
`DE` e `IT`, que llevan **las mismas claves en el mismo orden**. Un texto nuevo
hay que añadirlo a los dos; si falta en uno, sale en inglés en ese idioma.
Los parches de esa sesión están en `_build/parches/`.
