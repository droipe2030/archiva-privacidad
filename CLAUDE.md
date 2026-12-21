# archiva-privacidad

Sitio estático (GitHub Pages) con privacidad, términos, eliminar datos y contacto de la app Archiva, en es/en.
- Los HTML se generan con `python3 tool/build_site.py .`; editar textos en el script, no a mano.
- Debe describir con exactitud lo que hace la app (repo `droipe2030/archiva`): escáner de documentos que vencen,
  sin cuentas, sin servidores, sin analíticas; todo gratis con anuncios de Google AdMob (banner + pantalla completa en
  pausas naturales); la compra única "Quitar anuncios" solo los quita y no inicia AdMob; Drive (`drive.appdata`)
  opcional; Play Billing; ML Kit en el dispositivo. Ya NO hay PIN, huella, bóveda, gastos, vehículos ni resumen
  mensual (dic. 2026): no mencionarlos.
- La app enlaza a `privacidad.html`/`privacy.html`, `terminos.html`/`terms.html` y
  `eliminar-datos.html`/`delete-data.html` desde Ajustes → Privacidad: no cambiar esos nombres.
- Contacto: codezun@gmail.com · Desarrollador: Jose Zuniga.
- Paleta y logo = los de la app (`assets/style.css`, `assets/logo.png`).
- Commits directos a `main`.
- `app-ads.txt` de AdMob NO va aquí (AdMob solo mira la raíz del dominio): está en el repo
  `droipe2030/droipe2030.github.io`, cuyo `index.html` redirige a este sitio. No mover estas páginas a la raíz:
  la app y Play Console enlazan a `/archiva-privacidad/...`.
