# Web de Kuradorr

Web estática de Kuradorr (DJ · Techno Trance Journey), publicada en GitHub Pages:
**https://jacure.github.io/kuradorr/**

La documentación completa de funcionamiento (despliegue, logo, presskit, fotos, problemas conocidos) está fuera del repo, en `_DJ/web-kuradorr.md`. Este README recoge lo necesario para **actualizar contenido**.

---

## Antes de tocar nada

```bash
cd C:\Users\jacur\esolutions\_personal\_DJ\marca\web
git pull
```

La Action hace commits por su cuenta (cuando entra una sesión nueva), así que sin `git pull` el push puede ser rechazado. Si pasa: `git pull --rebase` y vuelve a hacer `git push`.

Cada `git push` a `main` publica la web en 1-2 minutos. Se puede ver el progreso en la pestaña **Actions** del repo.

---

## Qué hay en el repo

| Ruta | Para qué |
|---|---|
| `index.html` | La web (una sola página, sin dependencias externas) |
| `sesiones.json` | Lista de sesiones: la web pinta las 3 de mayor volumen y el resto en el archivo |
| `assets/fonts/` | Montserrat Bold, ExtraBold y Black |
| `assets/img/` | Fotos y miniaturas en WebP |
| `assets/logo/` | Logo para web, icono y favicons |
| `presskit/` | Presskit ES/EN en PDF, `kuradorr-logos.zip` y `kuradorr-fotos.zip` |
| `scripts/actualizar_sesiones.py` | Lee el RSS de YouTube y añade sesiones nuevas a `sesiones.json` |
| `.github/workflows/actualizar-sesiones.yml` | Action **Publicar web** |

`scripts/`, `.github/` y este README **no se publican** en la web.

---

## Sesiones (`sesiones.json`)

### Automático

Cada día a las 07:17 UTC (o a mano: **Actions → Publicar web → Run workflow**) se lee el feed de YouTube y se añaden las sesiones nuevas. Para que una sesión entre sola, **su título de YouTube tiene que seguir el formato**:

```
Peak Time Techno Mix 2026 | Charlotte de Witte, Adam Beyer, Space 92 | Techno Silo Vol. 27 🔥
└── género ──┘            └────────── artistas ──────────┘            └─ serie ─┘ └ vol ┘
```

Los Shorts y cualquier vídeo que no siga ese patrón se ignoran. El feed solo trae los 15 últimos vídeos: si se suben muchos Shorts seguidos sin que corra la Action, lanza **Run workflow** después de publicar la sesión.

### Campos de cada sesión

```json
{
  "youtube": "cd1e2wEmfME",
  "serie": "Trance Horizons",
  "vol": 26,
  "genero": "Trance",
  "artistas": ["Armin van Buuren", "Tiësto", "Giuseppe Ottaviani"],
  "duracion": "1 h 24 min",
  "fecha": "2026-11-08",
  "hearthis": "https://hearthis.at/kuradorr/trance-horizons-v26/",
  "miniatura": "assets/img/trance-horizons-v26.webp"
}
```

| Campo | Obligatorio | Notas |
|---|---|---|
| `youtube` | sí | ID del vídeo (lo que va después de `v=` o `youtu.be/`) |
| `serie`, `vol` | sí | Las 3 sesiones con `vol` más alto son las «Últimas sesiones» |
| `genero` | no | Etiqueta verde de la tarjeta |
| `artistas` | no | Lista; la Action los saca del título |
| `duracion` | no | **No viene en el feed**: añádela a mano si quieres que salga |
| `fecha` | no | Fecha de publicación en YouTube |
| `hearthis` | no | La Action lo deduce como `hearthis.at/kuradorr/<serie>-v<N>/`; corrígelo si no coincide |
| `miniatura` | no | Imagen propia en `assets/img/`. Sin ella se usa la miniatura de YouTube |

- **Lo que edites a mano no se sobrescribe.** La Action solo añade sesiones nuevas y rellena campos vacíos.
- **Añadir una sesión a mano** (título fuera de formato, o que no haya entrado): copia una entrada, cambia los datos y haz push. El orden en el archivo da igual.
- **El JSON tiene que ser válido** (comas entre entradas, comillas dobles). Si se rompe, la web sigue mostrando las 3 tarjetas que están escritas en `index.html` como respaldo, pero sin archivo.

### Miniatura propia (opcional)

Exporta la miniatura de YouTube a WebP de 640×360, guárdala como `assets/img/<serie>-v<N>.webp` (p. ej. `techno-bunker-v29.webp`) y añade `"miniatura": "assets/img/techno-bunker-v29.webp"` a la sesión. Así no depende de los servidores de YouTube.

---

## Otros cambios habituales en `index.html`

| Qué | Dónde |
|---|---|
| Textos de la bio | Sección `id="sobre"` |
| Series (cuadrícula de 8) | Bloque `class="series"` dentro de `id="sesiones"` |
| Radios, concursos, colaboraciones | Sección `id="radios"`: copia un `<a class="radio">` |
| Bio corta y ficha técnica del presskit | Sección `id="presskit"` |
| Email y redes | Sección `id="contacto"` |
| Título y descripción para Google y redes | `<title>`, `meta description` y `og:*` en el `<head>` |

Las tarjetas de sesiones del HTML (`id="ultimas"`) son solo de respaldo: el script las reemplaza con lo que haya en `sesiones.json`. No hace falta actualizarlas.

### Español e inglés

El español está en el propio HTML y el inglés en el atributo `data-en` de la misma etiqueta. **Si cambias un texto en español, cambia también su `data-en`**, y si añades uno nuevo, ponle el suyo:

```html
<p data-en="8th out of 27 sets (September 2026).">8.º puesto de 27 sets (septiembre 2026).</p>
```

Dentro de `data-en`, las comillas dobles se escriben `&quot;`. El título y la descripción en inglés están en `META`, en el script. El idioma se decide así: `?lang=en` o `?lang=es` en la URL, después lo último elegido con el botón y, si no, el idioma del navegador (español para es, eu, ca y gl; inglés para el resto). Para enviar la web en inglés: https://jacure.github.io/kuradorr/?lang=en

**Reglas de marca para los textos** (AGENTS.md): sin referencias explícitas a la máscara en bios y textos de perfil, sin la edad, lema «Techno Trance Journey».

---

## Presskit e imágenes

- **Los PDF no se editan aquí.** Se generan con `marca/_fuente/build_presskit.py` (los textos están dentro del script) y se sobrescriben en `presskit/` con el mismo nombre. Detalle en `_DJ/web-kuradorr.md`.
- **Al cambiar logo o fotos**, rehaz `presskit/kuradorr-logos.zip` y `presskit/kuradorr-fotos.zip` manteniendo los nombres, que son los que enlaza la web.
- **Imágenes para la web:** WebP, nombre descriptivo en kebab-case, 1600 px de ancho las horizontales y 1100 px las verticales. Sirve la skill `optimize-web-images`.
- **Límites de GitHub:** 100 MB por archivo y 1 GB por sitio; ahora la web ocupa unos 13 MB.

---

## Probar en local

```bash
python -m http.server 8000
```

Abre http://localhost:8000. Si abres `index.html` con doble clic, el navegador no deja leer `sesiones.json` y verás solo las tarjetas de respaldo.

Probar el lector de sesiones sin publicar nada: `python scripts/actualizar_sesiones.py` (modifica `sesiones.json` en local; revisa con `git diff`).

---

## Dominio propio (opcional)

1. Settings → Pages → Custom domain (p. ej. `kuradorr.com`) y marca **Enforce HTTPS** cuando aparezca.
2. DNS: `CNAME` de `www` a `jacure.github.io`, y para el dominio raíz los registros A de GitHub Pages (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153).
3. Cambia en `index.html` las URLs absolutas de `og:image`, `og:url` y `canonical`.
