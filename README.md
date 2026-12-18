# Archiva — privacidad, términos y soporte

Sitio estático (es/en) con las páginas legales de la app **Archiva**
(Google Play, paquete `com.jzuniga1995.EasyGratuity`).
Desarrollador: Jose Zuniga · codezun@gmail.com

| Página | Español | English |
|---|---|---|
| Inicio | `index.html` | `index-en.html` |
| Política de privacidad | `privacidad.html` | `privacy.html` |
| Términos de uso | `terminos.html` | `terms.html` |
| Eliminar datos | `eliminar-datos.html` | `delete-data.html` |
| Contacto | `contacto.html` | `contact.html` |

## Publicar con GitHub Pages
1. En GitHub: **Settings → Pages**.
2. *Source*: **Deploy from a branch** → rama `main`, carpeta `/ (root)` → **Save**.
3. En 1–2 minutos queda en `https://droipe2030.github.io/archiva-privacidad/`.

GitHub Pages gratis requiere que el repositorio sea **público** (en planes pagados puede ser privado).

## URLs para Play Console
- **Política de privacidad** (Contenido de la app → Política de privacidad y en la ficha):
  `https://droipe2030.github.io/archiva-privacidad/privacidad.html`
  (o la versión en inglés `privacy.html`).
- **Correo de contacto** de la ficha: `codezun@gmail.com`.
- **Sitio web** (opcional): `https://droipe2030.github.io/archiva-privacidad/`.
- **Eliminación de datos**: la app no crea cuentas, así que Play no exige esta URL; si la pide,
  usar `https://droipe2030.github.io/archiva-privacidad/eliminar-datos.html`.

Las respuestas para el formulario **Seguridad de los datos** están en [`DATA_SAFETY.md`](DATA_SAFETY.md).

## Editar
Los HTML se generan con `python3 tool/build_site.py .` (textos dentro del script). Estilos en
`assets/style.css` (paleta de la app, claro/oscuro automático) y logo en `assets/logo.png`.
Al cambiar algo importante, actualizar la fecha `DATE_ES`/`DATE_EN` del script.
