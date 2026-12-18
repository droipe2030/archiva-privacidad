# Respuestas para "Seguridad de los datos" (Play Console)

Play Console → Contenido de la app → **Seguridad de los datos**. Basado en lo que hace Archiva 2.0.0
(versionCode 3). El desarrollador es el responsable final de estas respuestas; si la app cambia, revisarlas.

## 1. Recopilación y uso compartido
- **¿Tu app recopila o comparte alguno de los tipos de datos del usuario requeridos?** → **Sí**
  (por los SDK de Google: AdMob en la versión gratis, ML Kit envía diagnósticos y, si el usuario activa el respaldo,
  los datos viajan a su Google Drive).
- **¿Todos los datos del usuario que recopila tu app se encriptan en tránsito?** → **Sí** (HTTPS).
- **¿Proporcionas una forma para que los usuarios soliciten que se borren sus datos?** → **Sí**
  (se borran en la app, desinstalando, o en Google Drive; ver `eliminar-datos.html`).
- **Cuentas:** la app **no** permite crear cuentas. "Acceder con Google" solo se usa para Drive.

> Nota: lo que se procesa **solo en el teléfono** (documentos, páginas, OCR, firma) **no** cuenta como
> "recopilado" según Google, porque no sale del dispositivo.

## 2. Tipos de datos a declarar

| Categoría → tipo | ¿Recopilado? | ¿Compartido? | ¿Opcional? | Propósito | Motivo |
|---|---|---|---|---|---|
| **Fotos y videos → Fotos** | Sí | No | Sí (opcional) | Funcionalidad de la app | Fotos de documentos en el respaldo de Google Drive que el usuario activa. |
| **Archivos y documentos → Archivos y documentos** | Sí | No | Sí (opcional) | Funcionalidad de la app | Respaldo (JSON/ZIP) en el Drive del usuario. |
| **Información personal → Dirección de correo electrónico** | Sí | No | Sí (opcional) | Funcionalidad de la app | Correo de la cuenta de Google al conectar Drive (se muestra en la app). |
| **Información y rendimiento de la app → Diagnóstico** | Sí | Sí | No | Análisis; Publicidad o marketing | Google ML Kit y AdMob envían datos técnicos del dispositivo y métricas. |
| **Información y rendimiento de la app → Registros de fallos** | Sí | Sí | No | Análisis; Publicidad o marketing | SDK de AdMob (versión gratis). |
| **ID del dispositivo u otros IDs → ID del dispositivo u otros IDs** | Sí | Sí | No | Publicidad o marketing; Análisis; Prevención de fraudes, seguridad y cumplimiento | ID de publicidad e identificadores que usa AdMob (versión gratis). |
| **Ubicación → Ubicación aproximada** | Sí | Sí | No | Publicidad o marketing; Análisis; Prevención de fraudes | AdMob estima la ubicación por la IP (versión gratis). |
| **Actividad en la app → Interacciones con la app** | Sí | Sí | No | Publicidad o marketing; Análisis; Prevención de fraudes | Interacciones con los anuncios (AdMob, versión gratis). |

> AdMob: los "Sí" de **Compartido** siguen la guía de Google para el SDK de anuncios
> (https://developers.google.com/admob/android/privacy/play-data-disclosure). Revisarla al publicar: Google la
> actualiza y manda sobre esta tabla. Con "Quitar anuncios" AdMob no se inicia, pero Play pide declarar lo que la app puede
> recopilar, así que se marca como no opcional.

Para cada uno: **¿Se procesan de forma efímera?** → No (Drive guarda el respaldo), excepto Diagnóstico → No lo
sabemos con certeza; dejar en "No".

**No declarar:** ubicación precisa, contactos, mensajes, audio, calendario, salud, información financiera (Google Play
procesa el pago; la app no recibe datos de pago), historial web.

### ¿Por qué Fotos, Archivos y Correo son "no compartido"?
Google indica que transferir datos a un proveedor de servicios que actúa en nombre del desarrollador, o por
acción explícita del usuario (el usuario activa el respaldo en su propio Drive), **no** se considera "compartir".

## 3. Prácticas de seguridad (sección opcional)
- Datos encriptados en tránsito: **Sí**.
- Los usuarios pueden pedir que se borren: **Sí**.
- (No marcar "revisión de seguridad independiente" salvo que se haga una.)

## Referencias
- Divulgación de datos de ML Kit: https://developers.google.com/ml-kit/android-data-disclosure
- Ayuda de Play sobre Seguridad de los datos: https://support.google.com/googleplay/android-developer/answer/10787469

## Otras secciones de "Contenido de la app"
- **Anuncios:** **Sí, contiene anuncios** (banner y pantalla completa de AdMob en la versión gratis;
  la compra única "Quitar anuncios" los quita).
- **ID de publicidad:** Sí, la app usa el ID de publicidad (lo declara el SDK de AdMob con el permiso `AD_ID`);
  propósito: Publicidad o marketing (y Análisis / Prevención de fraudes).
- **Acceso a la app:** Todas las funciones están disponibles sin restricciones (no hay inicio de sesión
  ni PIN).
- **Público objetivo:** 18+ (o 13+); no dirigida a niños.
- **Clasificación de contenido:** categoría "Utilidad, productividad, comunicación u otro"; todas las respuestas "No".
- **App financiera:** No (es un escáner y organizador de documentos, no ofrece servicios financieros).
- **App de salud:** No.
- **Permiso de alarmas exactas / servicio en primer plano:** la app no usa alarmas exactas; si Play pregunta por el
  tipo de servicio en primer plano, revisar el manifiesto combinado (lo declaran plugins, no la app).
