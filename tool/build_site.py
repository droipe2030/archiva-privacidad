"""Builds the static privacy site for Archiva (es/en). Run: python3 tool/build_site.py ."""
import os
import sys

OUT = sys.argv[1]
EMAIL = 'codezun@gmail.com'
DEV = 'Jose Zuniga'
DATE_ES = '17 de diciembre de 2026'
DATE_EN = 'December 17, 2026'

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
<meta name="theme-color" content="#124D36">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{c['other']}" href="{twin}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="top">
      <a class="brand" href="{'index.html' if lang == 'es' else 'index-en.html'}"><img src="assets/logo.svg" alt=""><span>Archiva</span></a>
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
<p>Archiva es una bóveda de documentos que funciona <strong>en tu teléfono</strong>. No tiene cuentas,
no tiene servidores propios y no usa analíticas. El desarrollador <strong>no recibe ni puede ver</strong>
tus documentos, fotos ni datos.</p>
<p>La <strong>versión gratuita</strong> muestra un anuncio pequeño (banner) de Google AdMob en las pantallas principales.
<strong>Premium</strong> lo quita y, con Premium, el sistema de anuncios ni siquiera se inicia. Los anuncios nunca ven tus
documentos ni tus fotos (detalles abajo).</p>
<div class="pills"><span class="pill">Sin cuentas</span><span class="pill">Sin servidores</span>
<span class="pill">Sin analíticas</span><span class="pill">Premium sin anuncios</span><span class="pill">No vendemos datos</span></div>'''),
    card('Quién es responsable', f'''
<p>Archiva es desarrollada por <strong>{DEV}</strong> (desarrollador independiente). Para cualquier consulta
sobre privacidad escribe a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>Esta política aplica a la app Archiva para Android (paquete <code>com.jzuniga1995.EasyGratuity</code>)
y a sus futuras versiones para iOS.</p>''', 'indigo'),
    card('Qué datos guarda la app (solo en tu dispositivo)', '''
<p>Todo lo que agregas se guarda en el almacenamiento interno de la app, en tu teléfono:</p>
<ul>
<li><strong>Documentos:</strong> título, categoría, carpeta, etiquetas, fechas (compra, vencimiento, garantía),
tienda, monto y moneda, notas y recordatorios.</li>
<li><strong>Fotos</strong> de facturas, productos, números de serie y comprobantes que escaneas o eliges de tu galería.</li>
<li><strong>Texto leído de las fotos</strong> (OCR), para autocompletar datos y buscar por contenido.</li>
<li><strong>Reclamos de garantía</strong>, sus notas y número de caso.</li>
<li><strong>Gastos del negocio</strong>, sus categorías y fotos de comprobantes.</li>
<li><strong>Vehículos</strong>, kilometraje y servicios de mantenimiento.</li>
<li><strong>Perfiles</strong> locales (por ejemplo "Casa" o "Negocio") y tus <strong>ajustes</strong> (idioma, tema, avisos).</li>
</ul>
<p>Estos datos <strong>no se envían</strong> al desarrollador ni a terceros. Solo salen del teléfono si tú decides
respaldarlos en tu Google Drive o compartirlos (ver más abajo).</p>'''),
    card('Seguridad', '''
<ul>
<li><strong>PIN:</strong> nunca se guarda tu PIN; solo un resumen criptográfico (PBKDF2-HMAC-SHA256 con sal) en el
almacén seguro del sistema (Android Keystore).</li>
<li><strong>Huella o rostro:</strong> lo verifica el sistema operativo. La app solo recibe "aprobado" o "rechazado";
nunca accede a tus datos biométricos.</li>
<li><strong>Bóveda:</strong> las fotos de los documentos protegidos se cifran con AES-256-GCM, con una clave guardada
en el Keystore, y solo se descifran en memoria. La bóveda nunca se incluye en respaldos, exportaciones,
búsquedas, el widget ni el texto de las notificaciones.</li>
<li><strong>Ocultar en recientes:</strong> puedes impedir que se vea el contenido de la app en la lista de apps recientes
y en capturas de pantalla.</li>
</ul>''', 'coral'),
    card('Servicios de Google que usa la app', '''
<h3>Google Play (compra de Premium)</h3>
<p>Premium es una compra única procesada por Google Play. El pago lo gestiona Google; la app solo recibe la
confirmación de que la compra existe y la recuerda en el teléfono. El desarrollador no recibe tus datos de pago.
Aplica la <a href="https://policies.google.com/privacy">Política de privacidad de Google</a>.</p>
<h3>Google AdMob (anuncios de la versión gratuita)</h3>
<p>En la versión gratuita, la app muestra un banner de Google AdMob encima de la barra inferior de las pantallas
principales (Inicio, Documentos, Escanear y Ajustes). Nunca aparece dentro de un documento, en los formularios,
en la bóveda ni en la pantalla de PIN. Para mostrar y medir los anuncios y evitar fraudes, el SDK de AdMob puede
recopilar y enviar a Google: el <strong>ID de publicidad</strong> del dispositivo y otros identificadores, la dirección IP (de la que
se puede estimar una <strong>ubicación aproximada</strong>), datos técnicos del dispositivo y de la app, e interacciones con los
anuncios. AdMob <strong>no</strong> tiene acceso a tus documentos, fotos, textos ni gastos.</p>
<p>Si vives en el Espacio Económico Europeo, el Reino Unido o Suiza (u otro lugar donde la ley lo exija), la app te
pide tu consentimiento con el formulario de Google antes de cargar anuncios, y puedes cambiar tu elección en
Ajustes → <em>Privacidad de los anuncios</em>. En cualquier lugar puedes restablecer o borrar tu ID de publicidad, o pedir
anuncios no personalizados, en los ajustes de Google de tu teléfono. Con <strong>Premium</strong> no se cargan anuncios ni se
inicia AdMob. Más información:
<a href="https://policies.google.com/technologies/partner-sites">cómo usa Google la información de las apps que usan sus servicios</a>.</p>
<h3>Google Drive (respaldo, opcional)</h3>
<p>Si tú lo activas, la app inicia sesión con tu cuenta de Google y pide únicamente el permiso
<code>drive.appdata</code>: acceso a una <strong>carpeta oculta y exclusiva de Archiva</strong> dentro de tu Drive. La app no
puede ver tus otros archivos. Los respaldos (documentos, fotos, gastos y vehículos, sin la bóveda) van
directamente de tu teléfono a <strong>tu</strong> Drive; el desarrollador no tiene acceso. El correo de la cuenta conectada se guarda
en el teléfono solo para mostrártelo. Puedes desconectar Drive en Ajustes, y borrar los respaldos desde
Google Drive → Configuración → Administrar apps → Archiva → Borrar datos ocultos de la app.</p>
<h3>Escáner y lectura de texto (Google ML Kit)</h3>
<p>El escáner de documentos y la lectura de texto (OCR) usan Google ML Kit y los servicios de Google Play
<strong>dentro del teléfono</strong>. Tus fotos y el texto leído no se envían a ningún servidor. Como indica Google, ML Kit puede
enviar a Google información técnica del dispositivo (fabricante, modelo, versión del sistema) y métricas de
rendimiento y uso de la función, con fines de diagnóstico; esa información no incluye tus fotos ni tus documentos.
Más información: <a href="https://developers.google.com/ml-kit/android-data-disclosure">divulgación de datos de ML Kit</a>.</p>''', 'indigo'),
    card('Permisos de Android', '''
<table>
<tr><th>Permiso</th><th>Para qué</th></tr>
<tr><td>Notificaciones</td><td>Avisarte antes de que venza un documento, de servicios del vehículo y del resumen mensual.</td></tr>
<tr><td>Ejecutar al iniciar</td><td>Volver a programar tus avisos después de reiniciar el teléfono.</td></tr>
<tr><td>Biometría</td><td>Desbloquear con huella o rostro, si lo activas.</td></tr>
<tr><td>Internet y estado de red</td><td>Para Google Drive (si lo activas), la compra en Google Play y los anuncios de la versión gratuita.</td></tr>
<tr><td>ID de publicidad</td><td>Lo usa Google AdMob para los anuncios de la versión gratuita (ver arriba).</td></tr>
<tr><td>Facturación de Google Play</td><td>Comprar y restaurar Premium.</td></tr>
<tr><td>Vibración, activación y servicio en primer plano</td><td>Usados por el sistema de notificaciones y recordatorios.</td></tr>
</table>
<p class="muted">La app no pide permiso de cámara, ubicación, contactos, micrófono ni almacenamiento general: el escáner,
la cámara y la galería se abren con los selectores del sistema y solo recibe la foto que tú eliges.</p>'''),
    card('Cuando tú compartes o exportas', '''
<p>Si eliges compartir fotos, un PDF, un paquete de reclamo, una hoja de cálculo, un ZIP o el reporte de gastos,
la app crea el archivo en una carpeta temporal y abre el menú de compartir de Android. Tú decides el destino
(correo, WhatsApp, etc.); a partir de ahí se aplica la política de esa app. Los archivos temporales se borran
en la siguiente exportación.</p>
<p>El <strong>widget</strong> de la pantalla de inicio muestra hasta tres documentos próximos a vencer. Si tienes un PIN activo,
solo muestra la cantidad, sin nombres. Nunca muestra documentos de la bóveda.</p>''', 'amber'),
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
<p>Archiva is a document vault that works <strong>on your phone</strong>. It has no accounts, no servers of its own, no
analytics. The developer <strong>does not receive and cannot see</strong> your documents, photos or data.</p>
<p>The <strong>free version</strong> shows a small Google AdMob banner ad on the main screens. <strong>Premium</strong> removes it and,
with Premium, the ad system does not even start. Ads never see your documents or photos (details below).</p>
<div class="pills"><span class="pill">No accounts</span><span class="pill">No servers</span>
<span class="pill">No analytics</span><span class="pill">Premium without ads</span><span class="pill">We don't sell data</span></div>'''),
    card('Who is responsible', f'''
<p>Archiva is developed by <strong>{DEV}</strong> (independent developer). For any privacy question, write to
<a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p>This policy applies to the Archiva app for Android (package <code>com.jzuniga1995.EasyGratuity</code>) and its future
iOS versions.</p>''', 'indigo'),
    card('What the app stores (only on your device)', '''
<p>Everything you add is stored in the app's private storage on your phone:</p>
<ul>
<li><strong>Documents:</strong> title, category, folder, tags, dates (purchase, expiry, warranty), store, amount and currency,
notes and reminders.</li>
<li><strong>Photos</strong> of receipts, products, serial numbers and expense receipts that you scan or pick from your gallery.</li>
<li><strong>Text read from photos</strong> (OCR), to fill in fields and search by content.</li>
<li><strong>Warranty claims</strong>, their notes and case number.</li>
<li><strong>Business expenses</strong>, their categories and receipt photos.</li>
<li><strong>Vehicles</strong>, odometer readings and maintenance services.</li>
<li>Local <strong>profiles</strong> (for example "Home" or "Business") and your <strong>settings</strong> (language, theme, reminders).</li>
</ul>
<p>This data is <strong>not sent</strong> to the developer or to third parties. It only leaves the phone if you choose to back it
up to your Google Drive or to share it (see below).</p>'''),
    card('Security', '''
<ul>
<li><strong>PIN:</strong> your PIN is never stored; only a cryptographic digest (salted PBKDF2-HMAC-SHA256) in the system's
secure store (Android Keystore).</li>
<li><strong>Fingerprint or face:</strong> verified by the operating system. The app only receives "approved" or "denied" and never
accesses your biometric data.</li>
<li><strong>Vault:</strong> photos of protected documents are encrypted with AES-256-GCM using a key kept in the Keystore, and are
only decrypted in memory. The vault is never included in backups, exports, search, the widget or notification texts.</li>
<li><strong>Hide in recents:</strong> you can prevent the app's content from showing in the recent apps list and in screenshots.</li>
</ul>''', 'coral'),
    card('Google services the app uses', '''
<h3>Google Play (Premium purchase)</h3>
<p>Premium is a one-time purchase processed by Google Play. Google handles the payment; the app only receives
confirmation that the purchase exists and remembers it on the phone. The developer does not receive your payment
details. The <a href="https://policies.google.com/privacy">Google Privacy Policy</a> applies.</p>
<h3>Google AdMob (ads in the free version)</h3>
<p>In the free version, the app shows a Google AdMob banner above the bottom bar of the main screens (Home, Documents,
Scan and Settings). It never appears inside a document, in forms, in the vault or on the PIN screen. To show and
measure ads and prevent fraud, the AdMob SDK may collect and send to Google: the device's <strong>advertising ID</strong> and other
identifiers, the IP address (from which an <strong>approximate location</strong> may be estimated), technical device and app data,
and interactions with the ads. AdMob has <strong>no</strong> access to your documents, photos, text or expenses.</p>
<p>If you live in the European Economic Area, the UK or Switzerland (or anywhere the law requires it), the app asks for
your consent with Google's form before loading ads, and you can change your choice in Settings → <em>Ad privacy</em>.
Anywhere, you can reset or delete your advertising ID, or ask for non-personalized ads, in your phone's Google
settings. With <strong>Premium</strong> no ads are loaded and AdMob is not started. More information:
<a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>.</p>
<h3>Google Drive (backup, optional)</h3>
<p>If you turn it on, the app signs in with your Google account and requests only the <code>drive.appdata</code> permission:
access to a <strong>hidden folder that only Archiva can use</strong> inside your Drive. The app cannot see your other files.
Backups (documents, photos, expenses and vehicles, never the vault) go straight from your phone to <strong>your</strong> Drive;
the developer has no access. The connected account's email is stored on the phone only to show it to you. You can
disconnect Drive in Settings, and delete backups in Google Drive → Settings → Manage apps → Archiva → Delete hidden
app data.</p>
<h3>Scanner and text recognition (Google ML Kit)</h3>
<p>The document scanner and text recognition (OCR) use Google ML Kit and Google Play services <strong>on the phone</strong>.
Your photos and the recognized text are not sent to any server. As Google states, ML Kit may send Google technical
device information (manufacturer, model, OS version) and performance and usage metrics of the feature for
diagnostics; this information does not include your photos or documents. More information:
<a href="https://developers.google.com/ml-kit/android-data-disclosure">ML Kit data disclosure</a>.</p>''', 'indigo'),
    card('Android permissions', '''
<table>
<tr><th>Permission</th><th>Why</th></tr>
<tr><td>Notifications</td><td>Remind you before a document expires, of vehicle services and of the monthly summary.</td></tr>
<tr><td>Run at startup</td><td>Reschedule your reminders after the phone restarts.</td></tr>
<tr><td>Biometrics</td><td>Unlock with fingerprint or face, if you turn it on.</td></tr>
<tr><td>Internet and network state</td><td>For Google Drive (if you turn it on), the Google Play purchase and the free version's ads.</td></tr>
<tr><td>Advertising ID</td><td>Used by Google AdMob for the free version's ads (see above).</td></tr>
<tr><td>Google Play billing</td><td>Buy and restore Premium.</td></tr>
<tr><td>Vibration, wake lock and foreground service</td><td>Used by the notification and reminder system.</td></tr>
</table>
<p class="muted">The app does not request camera, location, contacts, microphone or general storage permissions: the scanner,
camera and gallery open through the system pickers and the app only receives the photo you choose.</p>'''),
    card('When you share or export', '''
<p>If you choose to share photos, a PDF, a claim package, a spreadsheet, a ZIP file or the expense report, the app
creates the file in a temporary folder and opens Android's share menu. You choose the destination (email, WhatsApp,
etc.); from then on, that app's policy applies. Temporary files are deleted on the next export.</p>
<p>The <strong>home screen widget</strong> shows up to three documents that expire soon. With a PIN turned on, it only shows the
count, without names. It never shows vault documents.</p>''', 'amber'),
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
<p>Archiva te ayuda a guardar y organizar documentos (facturas, garantías, seguros, licencias, pasaportes, contratos,
suscripciones, gastos y vehículos) y te avisa antes de que venzan. Es una herramienta de organización personal:
<strong>no es asesoría legal, fiscal ni contable</strong>, y no sustituye los documentos originales.</p>''', 'indigo'),
    card('Gratis y Premium', '''
<ul>
<li>La versión gratis permite hasta 15 documentos y las funciones básicas.</li>
<li><strong>Premium</strong> es una <strong>compra única</strong> (no es suscripción) hecha a través de Google Play. Desbloquea las funciones
indicadas en la app para la cuenta de Google Play con la que compraste, y puedes restaurarla en otros dispositivos con
esa misma cuenta.</li>
<li>Los reembolsos se rigen por las <a href="https://support.google.com/googleplay/answer/2479637">políticas de reembolso de Google Play</a>.
Si una compra se reembolsa, Premium se desactiva, pero conservas el acceso a los datos que ya creaste (incluida la bóveda).</li>
</ul>'''),
    card('Tu responsabilidad', '''
<ul>
<li>Tus datos son tuyos y se guardan en tu dispositivo. Eres responsable de hacer respaldos (por ejemplo en Google Drive
o en un archivo ZIP). Si pierdes el teléfono o desinstalas la app sin respaldo, los datos no se pueden recuperar.</li>
<li>Si olvidas tu PIN no hay forma de recuperarlo: puedes quitar el bloqueo, pero se borran los documentos de la bóveda.</li>
<li>Revisa las fechas y montos que la app completa automáticamente (lectura de texto): pueden contener errores.</li>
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
<p>Archiva helps you store and organize documents (receipts, warranties, insurance, licenses, passports, contracts,
subscriptions, expenses and vehicles) and reminds you before they expire. It is a personal organization tool:
<strong>it is not legal, tax or accounting advice</strong>, and it does not replace original documents.</p>''', 'indigo'),
    card('Free and Premium', '''
<ul>
<li>The free version allows up to 15 documents and the basic features.</li>
<li><strong>Premium</strong> is a <strong>one-time purchase</strong> (not a subscription) made through Google Play. It unlocks the features shown
in the app for the Google Play account you bought it with, and you can restore it on other devices with that account.</li>
<li>Refunds follow the <a href="https://support.google.com/googleplay/answer/2479637">Google Play refund policies</a>. If a purchase is
refunded, Premium is turned off, but you keep access to the data you already created (including the vault).</li>
</ul>'''),
    card('Your responsibility', '''
<ul>
<li>Your data is yours and is stored on your device. You are responsible for making backups (for example to Google Drive
or a ZIP file). If you lose your phone or uninstall the app without a backup, the data cannot be recovered.</li>
<li>If you forget your PIN there is no way to recover it: you can remove the lock, but the vault documents are deleted.</li>
<li>Check the dates and amounts that the app fills in automatically (text recognition): they may contain mistakes.</li>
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
<li><strong>Un documento, gasto o vehículo:</strong> ábrelo y toca Eliminar. Se borran también sus fotos, recordatorios y notas.</li>
<li><strong>Un perfil:</strong> Ajustes → Perfiles. Su contenido se mueve a otro perfil (no se pierde sin que lo borres).</li>
<li><strong>La bóveda:</strong> ábrela y borra cada documento.</li>
</ul>''', 'indigo'),
    card('Borrar todo del teléfono', '''
<p>Desinstala Archiva, o ve a Ajustes de Android → Apps → Archiva → Almacenamiento → <strong>Borrar datos</strong>.
Esto elimina documentos, fotos, ajustes y la bóveda de forma permanente.</p>''', 'coral'),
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
consentimiento, puedes cambiarlo en Ajustes → <em>Privacidad de los anuncios</em>. Con Premium no se cargan anuncios.</p>''', 'indigo'),
    card('Compras', '''
<p>El registro de la compra de Premium lo guarda Google Play en tu cuenta de Google, no el desarrollador.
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
<li><strong>A document, expense or vehicle:</strong> open it and tap Delete. Its photos, reminders and notes are deleted too.</li>
<li><strong>A profile:</strong> Settings → Profiles. Its content moves to another profile (nothing is lost unless you delete it).</li>
<li><strong>The vault:</strong> open it and delete each document.</li>
</ul>''', 'indigo'),
    card('Delete everything from the phone', '''
<p>Uninstall Archiva, or go to Android Settings → Apps → Archiva → Storage → <strong>Clear data</strong>. This permanently deletes
documents, photos, settings and the vault.</p>''', 'coral'),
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
change it in Settings → <em>Ad privacy</em>. With Premium no ads are loaded.</p>''', 'indigo'),
    card('Purchases', '''
<p>The record of your Premium purchase is kept by Google Play in your Google account, not by the developer. You can see
it in Google Play → Payments &amp; subscriptions → Budget &amp; history.</p>'''),
    card('Need help?', f'''
<p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll guide you step by step.</p>''', 'indigo'),
])

# ---------------------------------------------------------------- contact
contact_es = card('Escríbenos', f'''
<p>Dudas, problemas con la app, sugerencias, solicitudes de privacidad o ayuda con Premium:</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Archiva">{EMAIL}</a></p>
<p class="muted">Desarrollador: {DEV}. Respondemos normalmente en 2 a 3 días hábiles. Para ayudarte más rápido,
indica el modelo de tu teléfono, la versión de Android y la versión de Archiva (Ajustes → Acerca de).
Nunca te pediremos tu PIN ni fotos de tus documentos.</p>''') + card('Antes de escribir', '''
<ul>
<li><strong>No llegan los avisos:</strong> revisa que las notificaciones de Archiva estén permitidas y que la app no esté
restringida por el ahorro de batería.</li>
<li><strong>Cambié de teléfono:</strong> restaura desde Google Drive o desde tu archivo ZIP en Ajustes → Respaldo y exportación, y restaura
Premium con la misma cuenta de Google Play.</li>
<li><strong>Olvidé mi PIN:</strong> en la pantalla de bloqueo toca "¿Olvidaste tu PIN?". Se puede quitar el bloqueo, pero se borran
los documentos de la bóveda.</li>
</ul>''', 'indigo')

contact_en = card('Write to us', f'''
<p>Questions, problems with the app, suggestions, privacy requests or help with Premium:</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Archiva">{EMAIL}</a></p>
<p class="muted">Developer: {DEV}. We usually reply within 2 to 3 business days. To help you faster, include your phone
model, Android version and Archiva version (Settings → About). We will never ask for your PIN or photos of your
documents.</p>''') + card('Before you write', '''
<ul>
<li><strong>Reminders don't arrive:</strong> check that Archiva's notifications are allowed and that battery saving isn't
restricting the app.</li>
<li><strong>I changed phones:</strong> restore from Google Drive or from your ZIP file in Settings → Backup and export, and restore Premium
with the same Google Play account.</li>
<li><strong>I forgot my PIN:</strong> on the lock screen tap "Forgot your PIN?". The lock can be removed, but the vault documents
are deleted.</li>
</ul>''', 'indigo')


def home(lang):
    es = lang == 'es'
    links = [
        ('privacidad.html' if es else 'privacy.html', 'Política de privacidad' if es else 'Privacy policy',
         'Qué datos hay y dónde se guardan' if es else 'What data there is and where it lives'),
        ('terminos.html' if es else 'terms.html', 'Términos de uso' if es else 'Terms of use',
         'Premium, responsabilidades y uso' if es else 'Premium, responsibilities and use'),
        ('eliminar-datos.html' if es else 'delete-data.html', 'Eliminar tus datos' if es else 'Delete your data',
         'Del teléfono y de Google Drive' if es else 'From the phone and Google Drive'),
        ('contacto.html' if es else 'contact.html', 'Contacto y soporte' if es else 'Contact and support', EMAIL),
    ]
    grid = '<div class="grid">' + ''.join(
        f'<a class="link-card" href="{h}"><strong>{t}</strong><span>{d}</span></a>' for h, t, d in links) + '</div>'
    intro = card('Archiva', (
        '<p>Bóveda de documentos importantes que escanea tus facturas, garantías, seguros, licencias, pasaportes '
        'y contratos, y te avisa antes de que venzan. Todo se guarda en tu teléfono: sin cuentas ni '
        'analíticas. La versión gratuita muestra un anuncio pequeño que Premium quita.</p>' if es else
        '<p>A vault for important documents that scans your receipts, warranties, insurance, licenses, passports '
        'and contracts, and reminds you before they expire. Everything stays on your phone: no accounts, '
        'no analytics. The free version shows a small ad that Premium removes.</p>'))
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
     'Las condiciones para usar Archiva y su versión Premium.', terms_es)
page('terms.html', 'en', 'terminos.html', 'Terms of use',
     'The conditions for using Archiva and its Premium version.', terms_en)
page('eliminar-datos.html', 'es', 'delete-data.html', 'Eliminar tus datos',
     'Cómo borrar todo lo que Archiva guarda, en el teléfono y en Google Drive.', delete_es)
page('delete-data.html', 'en', 'eliminar-datos.html', 'Delete your data',
     'How to delete everything Archiva keeps, on the phone and in Google Drive.', delete_en)
page('contacto.html', 'es', 'contact.html', 'Contacto', 'Estamos para ayudarte.', contact_es, show_updated=False)
page('contact.html', 'en', 'contacto.html', 'Contact', "We're here to help.", contact_en, show_updated=False)
print('ok')
