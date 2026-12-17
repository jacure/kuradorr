# Web de Kuradorr

Web estática de Kuradorr (DJ, Techno Trance Journey) publicada en GitHub Pages:
**https://jacure.github.io/kuradorr/**

## Qué hay aquí

| Ruta | Para qué |
|---|---|
| `index.html` | La web (una sola página, sin dependencias externas) |
| `sesiones.json` | Lista de sesiones. La web pinta las 3 últimas y el archivo desde aquí |
| `assets/` | Fuentes Montserrat, imágenes (WebP) y logo |
| `presskit/` | Presskit ES/EN en PDF, zip de logos y zip de fotos de prensa |
| `scripts/actualizar_sesiones.py` | Lee el RSS del canal de YouTube y añade sesiones nuevas a `sesiones.json` |
| `.github/workflows/actualizar-sesiones.yml` | Action «Publicar web»: actualiza sesiones y despliega en Pages |

## Puesta en marcha (una sola vez)

1. En GitHub crea un repositorio **público** y **vacío** llamado `kuradorr` (sin README ni licencia).
2. Desde esta carpeta:

   ```bash
   cd C:\Users\jacur\esolutions\_personal\_DJ\marca\web
   git init -b main
   git add .
   git commit -m "Web de Kuradorr"
   git remote add origin https://github.com/jacure/kuradorr.git
   git push -u origin main
   ```

   (Con GitHub CLI vale también: `gh repo create jacure/kuradorr --public --source . --push`.)
3. En el repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. **Actions → Publicar web → Run workflow** (el primer despliegue automático del push puede fallar si Pages aún no estaba activado; con relanzarlo basta).

En un par de minutos estará en https://jacure.github.io/kuradorr/

## Cómo se actualiza

- **Cada `git push` a `main`** vuelve a publicar la web.
- **Cada día a las 08:17** (hora de Vitoria, invierno) la Action lee el feed de YouTube y, si hay una sesión nueva, la añade a `sesiones.json`, hace commit y publica. También se puede lanzar a mano desde **Actions → Publicar web → Run workflow**.
- Solo se recogen vídeos cuyo título sigue el formato de sesión:
  `Género Mix 2026 | Artista, Artista, Artista | Serie Vol. 29 🔥`. Los Shorts y demás vídeos se ignoran.
- El enlace de Hearthis se deduce como `hearthis.at/kuradorr/<serie>-v<nº>/`. Si alguna vez no coincide, corrígelo a mano en `sesiones.json`.
- La duración no viene en el feed: añádela a mano si quieres que salga (`"duracion": "1 h 20 min"`).
- Como la Action hace commits, **haz `git pull` antes de tocar nada en local** para no tener conflictos.

## Cambios a mano frecuentes

- **Corregir o completar una sesión:** edita su entrada en `sesiones.json` (lo que edites no se sobrescribe).
- **Miniatura propia:** sube la imagen a `assets/img/` y pon `"miniatura": "assets/img/archivo.webp"`. Sin ese campo se usa la miniatura de YouTube.
- **Presskit nuevo:** sustituye los PDF de `presskit/` manteniendo los nombres.

## Dominio propio (opcional)

Para usar p. ej. `kuradorr.com`: Settings → Pages → Custom domain, y en el DNS un `CNAME` de `www` a `jacure.github.io` (o registros A a las IP de GitHub Pages para el dominio raíz). Después cambia las URLs absolutas de `og:image`, `og:url` y `canonical` en `index.html`.
