"""Builds the static privacy site for Archiva (es/en). Run: python3 tool/build_site.py ."""
import os
import sys

OUT = sys.argv[1]
EMAIL = 'codezun@gmail.com'
DEV = 'Jose Zuniga'
DATE_ES = '18 de diciembre de 2026'
DATE_EN = 'December 18, 2026'

L = {
    'es': dict(
        lang='es', other='en', other_label='English', slogan='Tus documentos, siempre vigentes',
        nav=[('privacidad.html', 'Privacidad'), ('terminos.html', 'Términos'),
             ('eliminar-datos.html', 'Eliminar datos'), ('contacto.html', 'Contacto')],
        footer=f'Archiva · Desarrollado por {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a>',
        updated=f'Última actualización: {DATE_ES}',
    ),
    'en': dict(
        lang='en', other='es', other_label='Español', slogan='Your documents, always valid',
        nav=[('privacy.html', 'Privacy'), ('terms.html', 'Terms'),
             ('delete-data.html', 'Delete data'), ('contact.html', 'Contact')],
        footer=f'Archiva · Developed by {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a>',
        updated=f'Last updated: {DATE_EN}',
    ),
}


def page(name, lang, twin, title, lead, body, show_updated=True):
    c = L[lang]
    nav = ' · '.join(f'<a href="{href}">{label}</a>' for href, label in c['nav'])
    updated = f'<p class="muted" style="color:#CFEBDC">{c["updated"]}</p>' if show_updated else ''
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Archiva</title>
<meta name="description" content="{lead}">
<meta name="theme-color" content="#043A11">
<link rel="icon" href="assets/logo.png" type="image/png">
<link rel="alternate" hreflang="{c['other']}" href="{twin}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="top">
      <a class="brand" href="{'index.html' if lang == 'es' else 'index-en.html'}"><img src="assets/logo.png" alt=""><span>Archiva</span></a>
      <a class="lang" href="{twin}" hreflang="{c['other']}">{c['other_label']}</a>
    </div>
    <h1>{title}</h1>
    <p>{lead}</p>
    {updated}
  </div>
</header>
<main>
{body}
</main>
<footer>
  <p>{nav}</p>
  <p>{c['footer']}</p>
</footer>
</body>
</html>
'''
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)


def card(title, html, dot=''):
    return f'<section class="card"><h2><span class="dot {dot}"></span>{title}</h2>\n{html}\n</section>\n'


# ---------------------------------------------------------------- privacy (es)
privacy_es = ''.join([
    card('En pocas palabras', '''
<p>Archiva es un escáner de documentos que te avisa antes de que venzan: pasaportes, licencias, seguros, contratos,
facturas y garantías. Funciona <strong>en tu teléfono</strong>: no tiene cuentas, no tiene servidores propios y no usa analíticas.
El desarrollador <strong>no recibe ni puede ver</strong> tus documentos, fotos ni datos.</p>
<p>Todas las funciones son <strong>gratis</strong>. La versión gratuita muestra anuncios de Google AdMob: un banner pequeño en las
pantallas principales y, de vez en cuando, un anuncio de pantalla completa en una pausa natural (después de guardar o
exportar). Con la compra única <strong>"Quitar anuncios"</strong> no se muestra ninguno y el sistema de anuncios ni siquiera se inicia.
Los anuncios nunca ven tus documentos ni tus fotos (detalles abajo).</p>
<div class="pills"><span class="pill">Sin cuentas</span><span class="pill">Sin servidores</span>
<span class="pill">Sin analíticas</span><span class="pill">Todo gratis</span><span class="pill">No vendemos datos</span></div>'''),
    card('Quién es responsable', f'''
<p>Archiva es desarrollada por <strong>{DEV}</strong> (desarrollador independiente). Para cualquier consulta
sobre privacidad escribe a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>Esta política aplica a la app Archiva para Android (paquete <code>com.jzuniga1995.EasyGratuity</code>)
y a sus futuras versiones para iOS.</p>''', 'indigo'),
    card('Qué datos guarda la app (solo en tu dispositivo)', '''
<p>Todo lo que agregas se guarda en el almacenamiento interno y privado de la app, en tu teléfono:</p>
<ul>
<li><strong>Documentos:</strong> nombre, categoría, carpeta, etiquetas, fechas (del documento, de vencimiento, de garantía),
tienda o emisor, monto y moneda si los escribes, notas, recordatorios y si se renueva cada año.</li>
<li><strong>Páginas escaneadas</strong> o fotos que eliges de tu galería (facturas, carnets, pasaportes, contratos, productos).</li>
<li><strong>Texto leído de las páginas</strong> (OCR), para autocompletar datos y buscar por contenido.</li>
<li><strong>Tu firma</strong>, si la dibujas para firmar una página: se guarda como imagen en el teléfono para la próxima vez.</li>
<li><strong>Reclamos de garantía</strong>, su mensaje, notas de seguimiento y número de caso.</li>
<li><strong>Perfiles</strong> locales (por ejemplo "Casa" o "Negocio") y tus <strong>ajustes</strong> (idioma, tema).</li>
</ul>
<p>Estos datos <strong>no se envían</strong> al desarrollador ni a terceros. Solo salen del teléfono si tú decides
respaldarlos en tu Google Drive o compartirlos (ver más abajo).</p>'''),
    card('Cómo se protegen en el teléfono', '''
<ul>
<li>Los datos viven en la carpeta privada de la app: otras apps no pueden leerlos.</li>
<li>La copia automática de Android a la nube de Google está <strong>desactivada</strong> para Archiva; solo hay respaldo si tú
lo haces (Google Drive o archivo ZIP).</li>
<li>Los archivos que preparas para compartir se crean en una carpeta temporal y se borran en la siguiente exportación.</li>
</ul>''', 'coral'),
    card('Servicios de Google que usa la app', '''
<h3>Google Play ("Quitar anuncios")</h3>
<p>"Quitar anuncios" es una compra única procesada por Google Play. El pago lo gestiona Google; la app solo recibe la
confirmación de que la compra existe y la recuerda en el teléfono. El desarrollador no recibe tus datos de pago.
Aplica la <a href="https://policies.google.com/privacy">Política de privacidad de Google</a>.</p>
<h3>Google AdMob (anuncios de la versión gratuita)</h3>
<p>En la versión gratuita, la app muestra un banner de Google AdMob encima de la barra inferior de las pantallas
principales (Inicio, Documentos, Escanear y Ajustes) y, de vez en cuando, un anuncio de pantalla completa en una pausa
natural: después de guardar un documento o de exportarlo, compartirlo o imprimirlo (como máximo uno cada dos pausas y
nunca dos en pocos minutos). Nunca aparece antes de escanear, dentro de un documento ni en los formularios.
Para mostrar y medir los anuncios y evitar fraudes, el SDK de AdMob puede recopilar y enviar a Google: el
<strong>ID de publicidad</strong> del dispositivo y otros identificadores, la dirección IP (de la que se puede estimar una
<strong>ubicación aproximada</strong>), datos técnicos del dispositivo y de la app, e interacciones con los anuncios.
AdMob <strong>no</strong> tiene acceso a tus documentos, páginas, textos ni a tu firma.</p>
<p>Si vives en el Espacio Económico Europeo, el Reino Unido o Suiza (u otro lugar donde la ley lo exija), la app te
pide tu consentimiento con el formulario de Google antes de cargar anuncios, y puedes cambiar tu elección en
Ajustes → Privacidad → <em>Privacidad de los anuncios</em>. En cualquier lugar puedes restablecer o borrar tu ID de publicidad,
o pedir anuncios no personalizados, en los ajustes de Google de tu teléfono. Con <strong>"Quitar anuncios"</strong> no se cargan
anuncios ni se inicia AdMob. Más información:
<a href="https://policies.google.com/technologies/partner-sites">cómo usa Google la información de las apps que usan sus servicios</a>.</p>
<h3>Google Drive (respaldo, opcional)</h3>
<p>Si tú lo activas, la app inicia sesión con tu cuenta de Google y pide únicamente el permiso
<code>drive.appdata</code>: acceso a una <strong>carpeta oculta y exclusiva de Archiva</strong> dentro de tu Drive. La app no
puede ver tus otros archivos. Los respaldos (tus documentos con sus páginas y datos) van directamente de tu teléfono a
<strong>tu</strong> Drive; el desarrollador no tiene acceso. El correo de la cuenta conectada se guarda en el teléfono solo para
mostrártelo. Puedes desconectar Drive en Ajustes, y borrar los respaldos desde
Google Drive → Configuración → Administrar apps → Archiva → Borrar datos ocultos de la app.</p>
<h3>Escáner y lectura de texto (Google ML Kit)</h3>
<p>El escáner de documentos (bordes, recorte y mejora de la imagen) y la lectura de texto (OCR) usan Google ML Kit y los
servicios de Google Play <strong>dentro del teléfono</strong>. Tus páginas y el texto leído no se envían a ningún servidor. Como indica
Google, ML Kit puede enviar a Google información técnica del dispositivo (fabricante, modelo, versión del sistema) y
métricas de rendimiento y uso de la función, con fines de diagnóstico; esa información no incluye tus fotos ni tus
documentos. Más información: <a href="https://developers.google.com/ml-kit/android-data-disclosure">divulgación de datos de ML Kit</a>.</p>''', 'indigo'),
    card('Permisos de Android', '''
<table>
<tr><th>Permiso</th><th>Para qué</th></tr>
<tr><td>Notificaciones</td><td>Avisarte antes de que venza un documento o una garantía.</td></tr>
<tr><td>Ejecutar al iniciar</td><td>Volver a programar tus avisos después de reiniciar el teléfono.</td></tr>
<tr><td>Internet y estado de red</td><td>Para Google Drive (si lo activas), la compra en Google Play y los anuncios de la versión gratuita.</td></tr>
<tr><td>ID de publicidad y API de anuncios de Android</td><td>Los usa Google AdMob para los anuncios de la versión gratuita (ver arriba).</td></tr>
<tr><td>Facturación de Google Play</td><td>Comprar y restaurar "Quitar anuncios".</td></tr>
<tr><td>Vibración, activación y servicio en primer plano</td><td>Usados por el sistema de notificaciones y recordatorios.</td></tr>
</table>
<p class="muted">La app no pide permiso de cámara, ubicación, contactos, micrófono, huella ni almacenamiento general: el escáner,
la cámara y la galería se abren con los selectores del sistema y la app solo recibe las páginas que tú eliges.</p>'''),
    card('Cuando tú compartes, exportas o imprimes', '''
<p>Si eliges exportar un PDF, compartir las páginas como JPG, enviar un paquete de reclamo, una hoja de cálculo o un ZIP,
la app crea el archivo en una carpeta temporal y abre el menú de compartir de Android. Tú decides el destino
(correo, WhatsApp, etc.); a partir de ahí se aplica la política de esa app. Al <strong>imprimir</strong>, el documento pasa al servicio
de impresión de Android que elijas.</p>
<p>El <strong>widget</strong> de la pantalla de inicio, si lo agregas, muestra los nombres de hasta tres documentos próximos a vencer.
Cualquiera que vea tu pantalla de inicio puede leerlos; puedes quitar el widget cuando quieras.</p>''', 'amber'),
    card('Conservación y eliminación', '''
<ul>
<li>Tus datos permanecen en tu teléfono hasta que los borras en la app.</li>
<li>Al <strong>desinstalar</strong> Archiva, Android borra todos sus datos del teléfono.</li>
<li>Los respaldos en tu Google Drive permanecen en tu cuenta hasta que los borres (ver arriba).</li>
<li>Como no hay cuentas ni servidores, el desarrollador no guarda ninguna copia que borrar.
Detalles en <a href="eliminar-datos.html">Eliminar datos</a>.</li>
<li>Los datos que recopila Google AdMob para los anuncios los conserva Google según su
<a href="https://policies.google.com/privacy">política de privacidad</a>; puedes restablecer tu ID de publicidad en los
ajustes de Google del teléfono.</li>
</ul>''', 'coral'),
    card('Niños', '''
<p>Archiva no está dirigida a menores de 13 años y el desarrollador no recopila a sabiendas datos de menores.
Los anuncios de la versión gratuita los sirve Google AdMob (ver arriba).</p>'''),
    card('Cambios en esta política', '''
<p>Si esta política cambia, se publicará aquí con una nueva fecha de actualización. Si un cambio afecta cómo
se tratan tus datos, también se avisará en la app.</p>''', 'indigo'),
    card('Contacto', f'''
<p>Preguntas o solicitudes sobre privacidad: <a href="mailto:{EMAIL}">{EMAIL}</a> · {DEV}.</p>'''),
])

# ---------------------------------------------------------------- privacy (en)
privacy_en = ''.join([
    card('In short', '''
<p>Archiva is a document scanner that reminds you before things expire: passports, licenses, insurance, contracts,
receipts and warranties. It works <strong>on your phone</strong>: no accounts, no servers of its own, no analytics. The developer
<strong>does not receive and cannot see</strong> your documents, photos or data.</p>
<p>Every feature is <strong>free</strong>. The free version shows Google AdMob ads: a small banner on the main screens and, now and
then, a full-screen ad at a natural break (after saving or exporting). With the one-time <strong>"Remove ads"</strong> purchase none
are shown and the ad system does not even start. Ads never see your documents or photos (details below).</p>
<div class="pills"><span class="pill">No accounts</span><span class="pill">No servers</span>
<span class="pill">No analytics</span><span class="pill">Everything free</span><span class="pill">We don't sell data</span></div>'''),
    card('Who is responsible', f'''
<p>Archiva is developed by <strong>{DEV}</strong> (independent developer). For any privacy question, write to
<a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>This policy applies to the Archiva app for Android (package <code>com.jzuniga1995.EasyGratuity</code>) and its future
iOS versions.</p>''', 'indigo'),
    card('What the app stores (only on your device)', '''
<p>Everything you add is stored in the app's private storage on your phone:</p>
<ul>
<li><strong>Documents:</strong> name, category, folder, tags, dates (document, expiry, warranty), store or issuer, amount and
currency if you type them, notes, reminders and whether it renews every year.</li>
<li><strong>Scanned pages</strong> or photos you pick from your gallery (receipts, ID cards, passports, contracts, products).</li>
<li><strong>Text read from the pages</strong> (OCR), to fill in fields and search by content.</li>
<li><strong>Your signature</strong>, if you draw one to sign a page: it is kept as an image on the phone for next time.</li>
<li><strong>Warranty claims</strong>, their message, follow-up notes and case number.</li>
<li>Local <strong>profiles</strong> (for example "Home" or "Business") and your <strong>settings</strong> (language, theme).</li>
</ul>
<p>This data is <strong>not sent</strong> to the developer or to third parties. It only leaves the phone if you choose to back it
up to your Google Drive or to share it (see below).</p>'''),
    card('How it is protected on the phone', '''
<ul>
<li>The data lives in the app's private folder: other apps cannot read it.</li>
<li>Android's automatic backup to Google's cloud is <strong>turned off</strong> for Archiva; there is only a backup if you make one
(Google Drive or a ZIP file).</li>
<li>Files you prepare for sharing are created in a temporary folder and deleted on the next export.</li>
</ul>''', 'coral'),
    card('Google services the app uses', '''
<h3>Google Play ("Remove ads")</h3>
<p>"Remove ads" is a one-time purchase processed by Google Play. Google handles the payment; the app only receives
confirmation that the purchase exists and remembers it on the phone. The developer does not receive your payment
details. The <a href="https://policies.google.com/privacy">Google Privacy Policy</a> applies.</p>
<h3>Google AdMob (ads in the free version)</h3>
<p>In the free version, the app shows a Google AdMob banner above the bottom bar of the main screens (Home, Documents,
Scan and Settings) and, now and then, a full-screen ad at a natural break: after saving a document or after exporting,
sharing or printing it (at most one every two breaks and never two within a few minutes). It never appears before
scanning, inside a document or in forms. To show and measure ads and prevent fraud, the AdMob SDK may collect and send
to Google: the device's <strong>advertising ID</strong> and other identifiers, the IP address (from which an
<strong>approximate location</strong> may be estimated), technical device and app data, and interactions with the ads. AdMob has
<strong>no</strong> access to your documents, pages, text or signature.</p>
<p>If you live in the European Economic Area, the UK or Switzerland (or anywhere the law requires it), the app asks for
your consent with Google's form before loading ads, and you can change your choice in Settings → Privacy →
<em>Ad privacy</em>. Anywhere, you can reset or delete your advertising ID, or ask for non-personalized ads, in your phone's
Google settings. With <strong>"Remove ads"</strong> no ads are loaded and AdMob is not started. More information:
<a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>.</p>
<h3>Google Drive (backup, optional)</h3>
<p>If you turn it on, the app signs in with your Google account and requests only the <code>drive.appdata</code> permission:
access to a <strong>hidden folder that only Archiva can use</strong> inside your Drive. The app cannot see your other files.
Backups (your documents with their pages and data) go straight from your phone to <strong>your</strong> Drive; the developer has
no access. The connected account's email is stored on the phone only to show it to you. You can disconnect Drive in
Settings, and delete backups in Google Drive → Settings → Manage apps → Archiva → Delete hidden app data.</p>
<h3>Scanner and text recognition (Google ML Kit)</h3>
<p>The document scanner (edges, cropping and image cleanup) and text recognition (OCR) use Google ML Kit and Google Play
services <strong>on the phone</strong>. Your pages and the recognized text are not sent to any server. As Google states, ML Kit may
send Google technical device information (manufacturer, model, OS version) and performance and usage metrics of the
feature for diagnostics; this information does not include your photos or documents. More information:
<a href="https://developers.google.com/ml-kit/android-data-disclosure">ML Kit data disclosure</a>.</p>''', 'indigo'),
    card('Android permissions', '''
<table>
<tr><th>Permission</th><th>Why</th></tr>
<tr><td>Notifications</td><td>Remind you before a document or a warranty expires.</td></tr>
<tr><td>Run at startup</td><td>Reschedule your reminders after the phone restarts.</td></tr>
<tr><td>Internet and network state</td><td>For Google Drive (if you turn it on), the Google Play purchase and the free version's ads.</td></tr>
<tr><td>Advertising ID and Android ad APIs</td><td>Used by Google AdMob for the free version's ads (see above).</td></tr>
<tr><td>Google Play billing</td><td>Buy and restore "Remove ads".</td></tr>
<tr><td>Vibration, wake lock and foreground service</td><td>Used by the notification and reminder system.</td></tr>
</table>
<p class="muted">The app does not request camera, location, contacts, microphone, fingerprint or general storage permissions:
the scanner, camera and gallery open through the system pickers and the app only receives the pages you choose.</p>'''),
    card('When you share, export or print', '''
<p>If you choose to export a PDF, share the pages as JPG, or send a claim package, a spreadsheet or a ZIP file, the app
creates the file in a temporary folder and opens Android's share menu. You choose the destination (email, WhatsApp,
etc.); from then on, that app's policy applies. When you <strong>print</strong>, the document goes to the Android print service you
choose.</p>
<p>The <strong>home screen widget</strong>, if you add it, shows the names of up to three documents that expire soon. Anyone who sees
your home screen can read them; you can remove the widget at any time.</p>''', 'amber'),
    card('Retention and deletion', '''
<ul>
<li>Your data stays on your phone until you delete it in the app.</li>
<li>When you <strong>uninstall</strong> Archiva, Android deletes all of its data from the phone.</li>
<li>Backups in your Google Drive stay in your account until you delete them (see above).</li>
<li>Since there are no accounts or servers, the developer keeps no copy to delete.
Details in <a href="delete-data.html">Delete data</a>.</li>
<li>Data collected by Google AdMob for ads is kept by Google under its
<a href="https://policies.google.com/privacy">privacy policy</a>; you can reset your advertising ID in your phone's Google settings.</li>
</ul>''', 'coral'),
    card('Children', '''
<p>Archiva is not directed to children under 13 and the developer does not knowingly collect data from children.
The free version's ads are served by Google AdMob (see above).</p>'''),
    card('Changes to this policy', '''
<p>If this policy changes, it will be published here with a new update date. If a change affects how your data is
handled, it will also be announced in the app.</p>''', 'indigo'),
    card('Contact', f'''
<p>Privacy questions or requests: <a href="mailto:{EMAIL}">{EMAIL}</a> · {DEV}.</p>'''),
])

# ---------------------------------------------------------------- terms
terms_es = ''.join([
    card('Aceptación', '''
<p>Al usar Archiva aceptas estos términos. Si no estás de acuerdo, no uses la app.</p>'''),
    card('Qué es Archiva', '''
<p>Archiva te ayuda a escanear, guardar y organizar documentos (pasaportes, licencias, seguros, contratos, facturas y
garantías), te avisa antes de que venzan y te ayuda a preparar reclamos de garantía. Es una herramienta de organización
personal: <strong>no es asesoría legal, fiscal ni contable</strong>, y no sustituye los documentos originales.</p>''', 'indigo'),
    card('Gratis con anuncios y "Quitar anuncios"', '''
<ul>
<li>Todas las funciones son gratis y sin límite de documentos. La versión gratuita muestra anuncios de Google AdMob.</li>
<li><strong>"Quitar anuncios"</strong> es una <strong>compra única</strong> (no es suscripción) hecha a través de Google Play. Solo quita los
anuncios; no desbloquea funciones. Vale para la cuenta de Google Play con la que compraste, y puedes restaurarla en otros
dispositivos con esa misma cuenta.</li>
<li>Los reembolsos se rigen por las <a href="https://support.google.com/googleplay/answer/2479637">políticas de reembolso de Google Play</a>.
Si una compra se reembolsa, los anuncios vuelven a mostrarse; tus datos no se tocan.</li>
</ul>'''),
    card('Tu responsabilidad', '''
<ul>
<li>Tus datos son tuyos y se guardan en tu dispositivo. Eres responsable de hacer respaldos (por ejemplo en Google Drive
o en un archivo ZIP). Si pierdes el teléfono o desinstalas la app sin respaldo, los datos no se pueden recuperar.</li>
<li>Revisa las fechas, la tienda y la garantía que la app completa automáticamente al leer el texto: pueden contener errores.</li>
<li>La firma que colocas en una página es una imagen de tu firma, no una firma electrónica certificada. Úsala solo en
documentos que te corresponda firmar.</li>
<li>Los avisos dependen del sistema del teléfono (ahorro de batería, permisos de notificación). No garantizamos que
lleguen siempre a la hora exacta.</li>
</ul>''', 'coral'),
    card('Garantías y responsabilidad', '''
<p>La app se ofrece "tal cual", sin garantías de ningún tipo. En la medida que lo permita la ley, el desarrollador no es
responsable de pérdidas de datos, vencimientos no avisados, reclamos rechazados ni daños indirectos derivados del uso
de la app.</p>''', 'amber'),
    card('Uso permitido', '''
<p>No uses la app para guardar contenido ilegal ni para fines ilícitos. No intentes copiar, descompilar o redistribuir
la app salvo lo que permita la ley.</p>'''),
    card('Cambios y contacto', f'''
<p>Estos términos pueden actualizarse; la versión vigente estará siempre en esta página. Contacto:
<a href="mailto:{EMAIL}">{EMAIL}</a> · {DEV}.</p>''', 'indigo'),
])

terms_en = ''.join([
    card('Acceptance', '''
<p>By using Archiva you agree to these terms. If you don't agree, don't use the app.</p>'''),
    card('What Archiva is', '''
<p>Archiva helps you scan, store and organize documents (passports, licenses, insurance, contracts, receipts and
warranties), reminds you before they expire and helps you prepare warranty claims. It is a personal organization tool:
<strong>it is not legal, tax or accounting advice</strong>, and it does not replace original documents.</p>''', 'indigo'),
    card('Free with ads and "Remove ads"', '''
<ul>
<li>Every feature is free, with no document limit. The free version shows Google AdMob ads.</li>
<li><strong>"Remove ads"</strong> is a <strong>one-time purchase</strong> (not a subscription) made through Google Play. It only removes the ads;
it does not unlock features. It applies to the Google Play account you bought it with, and you can restore it on other
devices with that account.</li>
<li>Refunds follow the <a href="https://support.google.com/googleplay/answer/2479637">Google Play refund policies</a>. If a purchase is
refunded, ads are shown again; your data is not touched.</li>
</ul>'''),
    card('Your responsibility', '''
<ul>
<li>Your data is yours and is stored on your device. You are responsible for making backups (for example to Google Drive
or a ZIP file). If you lose your phone or uninstall the app without a backup, the data cannot be recovered.</li>
<li>Check the dates, store and warranty that the app fills in automatically from the text it reads: they may contain mistakes.</li>
<li>The signature you place on a page is an image of your signature, not a certified electronic signature. Only use it on
documents that are yours to sign.</li>
<li>Reminders depend on the phone's system (battery saving, notification permissions). We don't guarantee they always
arrive at the exact time.</li>
</ul>''', 'coral'),
    card('Warranties and liability', '''
<p>The app is provided "as is", without warranties of any kind. To the extent permitted by law, the developer is not
liable for data loss, missed expirations, rejected claims or indirect damages arising from the use of the app.</p>''', 'amber'),
    card('Acceptable use', '''
<p>Don't use the app to store illegal content or for unlawful purposes. Don't try to copy, decompile or redistribute
the app except as permitted by law.</p>'''),
    card('Changes and contact', f'''
<p>These terms may be updated; the current version will always be on this page. Contact:
<a href="mailto:{EMAIL}">{EMAIL}</a> · {DEV}.</p>''', 'indigo'),
])

# ---------------------------------------------------------------- delete data
delete_es = ''.join([
    card('No hay cuenta que borrar', '''
<p>Archiva no tiene cuentas ni servidores: el desarrollador <strong>no guarda ningún dato tuyo</strong>. Todo está en tu
teléfono y, si lo activaste, en tu propio Google Drive. Tú controlas ambos.</p>'''),
    card('Borrar datos dentro de la app', '''
<ul>
<li><strong>Un documento:</strong> ábrelo y toca Eliminar. Se borran también sus páginas, recordatorios, etiquetas y su reclamo.</li>
<li><strong>Un perfil:</strong> Ajustes → Perfiles. Su contenido se mueve a otro perfil (no se pierde sin que lo borres).</li>
<li><strong>Carpetas, categorías y etiquetas:</strong> Ajustes → Organizar.</li>
</ul>''', 'indigo'),
    card('Borrar todo del teléfono', '''
<p>Desinstala Archiva, o ve a Ajustes de Android → Apps → Archiva → Almacenamiento → <strong>Borrar datos</strong>.
Esto elimina documentos, páginas, tu firma guardada y los ajustes de forma permanente.</p>''', 'coral'),
    card('Borrar los respaldos de Google Drive', '''
<ol>
<li>En la app: Ajustes → Respaldo y exportación → <strong>Desconectar</strong> Google Drive.</li>
<li>En <a href="https://drive.google.com/drive/settings">drive.google.com</a> (computadora): Configuración → <strong>Administrar apps</strong>
→ Archiva → Opciones → <strong>Borrar datos ocultos de la app</strong>.</li>
<li>Para quitarle el acceso a tu cuenta: <a href="https://myaccount.google.com/connections">myaccount.google.com/connections</a>
→ Archiva → Eliminar todas las conexiones.</li>
</ol>''', 'amber'),
    card('Datos de los anuncios', '''
<p>Los datos de los anuncios de la versión gratuita los recopila Google AdMob, no el desarrollador. Puedes restablecer o
borrar tu ID de publicidad en los ajustes de Google del teléfono (Ajustes → Google → Anuncios). Si la app te pidió
consentimiento, puedes cambiarlo en Ajustes → Privacidad → <em>Privacidad de los anuncios</em>. Con "Quitar anuncios" no se
cargan anuncios.</p>''', 'indigo'),
    card('Compras', '''
<p>El registro de la compra de "Quitar anuncios" lo guarda Google Play en tu cuenta de Google, no el desarrollador.
Puedes consultarlo en Google Play → Pagos y suscripciones → Presupuesto e historial.</p>'''),
    card('¿Necesitas ayuda?', f'''
<p>Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> y te guiamos paso a paso.</p>''', 'indigo'),
])

delete_en = ''.join([
    card('There is no account to delete', '''
<p>Archiva has no accounts and no servers: the developer <strong>keeps none of your data</strong>. Everything is on your phone
and, if you turned it on, in your own Google Drive. You control both.</p>'''),
    card('Delete data inside the app', '''
<ul>
<li><strong>A document:</strong> open it and tap Delete. Its pages, reminders, tags and claim are deleted too.</li>
<li><strong>A profile:</strong> Settings → Profiles. Its content moves to another profile (nothing is lost unless you delete it).</li>
<li><strong>Folders, categories and tags:</strong> Settings → Organize.</li>
</ul>''', 'indigo'),
    card('Delete everything from the phone', '''
<p>Uninstall Archiva, or go to Android Settings → Apps → Archiva → Storage → <strong>Clear data</strong>. This permanently deletes
documents, pages, your saved signature and settings.</p>''', 'coral'),
    card('Delete backups from Google Drive', '''
<ol>
<li>In the app: Settings → Backup and export → <strong>Disconnect</strong> Google Drive.</li>
<li>On <a href="https://drive.google.com/drive/settings">drive.google.com</a> (computer): Settings → <strong>Manage apps</strong> → Archiva →
Options → <strong>Delete hidden app data</strong>.</li>
<li>To remove its access to your account: <a href="https://myaccount.google.com/connections">myaccount.google.com/connections</a>
→ Archiva → Delete all connections.</li>
</ol>''', 'amber'),
    card('Ad data', '''
<p>Data for the free version's ads is collected by Google AdMob, not by the developer. You can reset or delete your
advertising ID in your phone's Google settings (Settings → Google → Ads). If the app asked for your consent, you can
change it in Settings → Privacy → <em>Ad privacy</em>. With "Remove ads" no ads are loaded.</p>''', 'indigo'),
    card('Purchases', '''
<p>The record of your "Remove ads" purchase is kept by Google Play in your Google account, not by the developer. You can
see it in Google Play → Payments &amp; subscriptions → Budget &amp; history.</p>'''),
    card('Need help?', f'''
<p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll guide you step by step.</p>''', 'indigo'),
])

# ---------------------------------------------------------------- contact
contact_es = card('Escríbenos', f'''
<p>Dudas, problemas con la app, sugerencias, solicitudes de privacidad o ayuda con "Quitar anuncios":</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Archiva">{EMAIL}</a></p>
<p class="muted">Desarrollador: {DEV}. Respondemos normalmente en 2 a 3 días hábiles. Para ayudarte más rápido,
indica el modelo de tu teléfono, la versión de Android y la versión de Archiva (Ajustes → Acerca de).
Nunca te pediremos fotos de tus documentos.</p>''') + card('Antes de escribir', '''
<ul>
<li><strong>No llegan los avisos:</strong> revisa que las notificaciones de Archiva estén permitidas y que la app no esté
restringida por el ahorro de batería.</li>
<li><strong>Cambié de teléfono:</strong> restaura desde Google Drive o desde tu archivo ZIP en Ajustes → Respaldo y exportación, y
restaura "Quitar anuncios" con la misma cuenta de Google Play.</li>
<li><strong>El escáner no abre:</strong> actualiza los servicios de Google Play; mientras tanto puedes usar "Importar fotos".</li>
</ul>''', 'indigo')

contact_en = card('Write to us', f'''
<p>Questions, problems with the app, suggestions, privacy requests or help with "Remove ads":</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Archiva">{EMAIL}</a></p>
<p class="muted">Developer: {DEV}. We usually reply within 2 to 3 business days. To help you faster, include your phone
model, Android version and Archiva version (Settings → About). We will never ask for photos of your documents.</p>''') + card('Before you write', '''
<ul>
<li><strong>Reminders don't arrive:</strong> check that Archiva's notifications are allowed and that battery saving isn't
restricting the app.</li>
<li><strong>I changed phones:</strong> restore from Google Drive or from your ZIP file in Settings → Backup and export, and restore
"Remove ads" with the same Google Play account.</li>
<li><strong>The scanner doesn't open:</strong> update Google Play services; meanwhile you can use "Import photos".</li>
</ul>''', 'indigo')


def home(lang):
    es = lang == 'es'
    links = [
        ('privacidad.html' if es else 'privacy.html', 'Política de privacidad' if es else 'Privacy policy',
         'Qué datos hay y dónde se guardan' if es else 'What data there is and where it lives'),
        ('terminos.html' if es else 'terms.html', 'Términos de uso' if es else 'Terms of use',
         'Anuncios, "Quitar anuncios" y uso' if es else 'Ads, "Remove ads" and use'),
        ('eliminar-datos.html' if es else 'delete-data.html', 'Eliminar tus datos' if es else 'Delete your data',
         'Del teléfono y de Google Drive' if es else 'From the phone and Google Drive'),
        ('contacto.html' if es else 'contact.html', 'Contacto y soporte' if es else 'Contact and support', EMAIL),
    ]
    grid = '<div class="grid">' + ''.join(
        f'<a class="link-card" href="{h}"><strong>{t}</strong><span>{d}</span></a>' for h, t, d in links) + '</div>'
    intro = card('Archiva', (
        '<p>Escáner de documentos que te avisa antes de que venzan: pasaportes, licencias, seguros, contratos, '
        'facturas y garantías. Escanea varias páginas, lee el texto, exporta a PDF, firma y prepara reclamos de '
        'garantía. Todo se guarda en tu teléfono: sin cuentas ni analíticas. Todo es gratis con anuncios; '
        'una compra única los quita.</p>' if es else
        '<p>A document scanner that reminds you before things expire: passports, licenses, insurance, contracts, '
        'receipts and warranties. Scan several pages, read the text, export to PDF, sign and prepare warranty '
        'claims. Everything stays on your phone: no accounts, no analytics. Everything is free with ads; a '
        'one-time purchase removes them.</p>'))
    return intro + grid


os.makedirs(OUT, exist_ok=True)
page('index.html', 'es', 'index-en.html', 'Tus documentos, siempre vigentes',
     'Privacidad, términos y soporte de la app Archiva.', home('es'), show_updated=False)
page('index-en.html', 'en', 'index.html', 'Your documents, always valid',
     'Privacy, terms and support for the Archiva app.', home('en'), show_updated=False)
page('privacidad.html', 'es', 'privacy.html', 'Política de privacidad',
     'Tus documentos se quedan en tu teléfono. Aquí explicamos exactamente qué hace la app con tus datos.', privacy_es)
page('privacy.html', 'en', 'privacidad.html', 'Privacy policy',
     'Your documents stay on your phone. Here is exactly what the app does with your data.', privacy_en)
page('terminos.html', 'es', 'terms.html', 'Términos de uso',
     'Las condiciones para usar Archiva y la compra "Quitar anuncios".', terms_es)
page('terms.html', 'en', 'terminos.html', 'Terms of use',
     'The conditions for using Archiva and the "Remove ads" purchase.', terms_en)
page('eliminar-datos.html', 'es', 'delete-data.html', 'Eliminar tus datos',
     'Cómo borrar todo lo que Archiva guarda, en el teléfono y en Google Drive.', delete_es)
page('delete-data.html', 'en', 'eliminar-datos.html', 'Delete your data',
     'How to delete everything Archiva keeps, on the phone and in Google Drive.', delete_en)
page('contacto.html', 'es', 'contact.html', 'Contacto', 'Estamos para ayudarte.', contact_es, show_updated=False)
page('contact.html', 'en', 'contacto.html', 'Contact', "We're here to help.", contact_en, show_updated=False)
print('ok')
