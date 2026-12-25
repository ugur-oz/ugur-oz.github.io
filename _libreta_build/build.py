#!/usr/bin/env python3
"""Libreta web sitesi üretici. Çalıştır: python3 _libreta_build/build.py
Bağımlılık yok. Çıktı: libreta/ (ES kök, en/, de/), şablon sayfaları, sitemap, llms.txt.
Mesaj metinleri uygulamanın ARB dosyalarından birebir alınmıştır (lib/l10n/app_*.arb).
Sadece uygulamada gerçekten olan özellikler yazılır (bkz. buyume/reklam-edilebilir-ozellikler.md)."""
import html, json, os, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tour import TOUR

ROOT = os.path.join(os.path.dirname(__file__), '..', 'libreta')
BASE = 'https://ugur-oz.github.io/libreta'
PKG = 'app.randevudefteri.randevu_defteri'
TODAY = datetime.date.today().isoformat()

def play(lang, campaign):
    hl = {'es': 'es', 'en': 'en', 'de': 'de'}[lang]
    return (f'https://play.google.com/store/apps/details?id={PKG}&hl={hl}'
            f'&referrer=utm_source%3Dsite%26utm_medium%3Dweb%26utm_campaign%3D{campaign}')

def e(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- textos
L = {
 'es': {
  'dir': '', 'htmllang': 'es', 'name': 'Libreta: Agenda de Citas Salón',
  'title': 'Libreta: agenda de citas gratis con recordatorios por WhatsApp',
  'desc': 'Agenda de citas sencilla para peluqueras, barberos, uñas, pestañas y estética. Recordatorios por WhatsApp con un toque. Sin cuenta, sin límites, tus datos en tu teléfono.',
  'h1': 'Tu agenda de citas de papel, ahora en el móvil',
  'lead': 'Gratis, sin límites y sin cuenta. Envía recordatorios por WhatsApp con un toque y pierde menos citas.',
  'cta': 'Descargar en Google Play', 'beta': 'Libreta está en prueba cerrada en Google Play. Muy pronto disponible para todos.',
  'for': 'Para peluqueras, barberos, manicuristas, especialistas en pestañas y cejas, esteticistas, masajistas y entrenadores personales que trabajan por su cuenta.',
  'free_h': 'Gratis para siempre',
  'free': ['Calendario por día, semana y mes con tu horario y descansos',
           'Clientes y citas ilimitados, también citas que se repiten',
           'Recordatorios y confirmaciones por WhatsApp o SMS con un toque, desde tu propio número',
           'Comparte tus huecos libres en un solo mensaje de WhatsApp y tu clienta elige la hora',
           '¿Tienes WhatsApp y WhatsApp Business? Elige desde cuál sale cada mensaje',
           'Plantillas de mensajes listas y editables',
           'Cobros, señales y lo que has ganado hoy',
           'Copia de seguridad cifrada que guardas tú y exportación CSV',
           'Bloqueo con huella'],
  'pro_h': 'Pro (opcional)',
  'pro': ['Lista de recordatorios de mañana: todos tus clientes en una lista, un toque por mensaje',
          'Gastos y beneficio neto',
          '7 días de prueba gratis. Al terminar vuelves al plan gratuito: nada se bloquea y no pierdes datos.'],
  'priv_h': 'Privada desde el diseño',
  'priv': ['Sin cuenta ni servidor: todo se guarda solo en tu teléfono',
           'Sin anuncios y sin vender datos',
           'Los mensajes los envías tú desde tu WhatsApp. La app nunca envía nada sola',
           'Funciona sin internet'],
  'tpl_h': 'Plantillas de mensajes para tus clientas',
  'tpl_lead': 'Textos listos para copiar y pegar en WhatsApp. En Libreta se rellenan solos con el nombre, la fecha y la hora.',
  'faq_h': 'Preguntas frecuentes',
  'faq': [('¿Libreta es gratis?', 'Sí. La agenda, los clientes, las citas ilimitadas y los recordatorios por WhatsApp son gratis para siempre. Pro es opcional.'),
          ('¿Necesito crear una cuenta?', 'No. Abres la app y empiezas. Tus datos se guardan solo en tu teléfono.'),
          ('¿La app envía los mensajes sola?', 'No. Libreta abre tu WhatsApp o tu app de SMS con el texto listo y tú pulsas enviar, desde tu propio número.'),
          ('¿Funciona con WhatsApp Business?', 'Sí. Si tienes WhatsApp y WhatsApp Business, eliges desde cuál sale cada mensaje.'),
          ('¿Qué pasa si cambio de teléfono?', 'Haz una copia de seguridad cifrada desde la app, guárdala donde quieras y restáurala en el teléfono nuevo.')],
  'copy': 'Copiar', 'copied': 'Copiado', 'example': 'Ejemplo para', 'back': 'Todas las plantillas',
  'home': 'Inicio', 'privacy': 'Privacidad', 'langs': 'Idioma',
  'tpl_faq': [('¿Puedo cambiar el texto?', 'Sí. En Libreta puedes editar cada plantilla y volver al texto original cuando quieras.'),
              ('¿Se envía automáticamente?', 'No. El mensaje se abre en tu WhatsApp o SMS con el texto listo y lo envías tú.'),
              ('¿Cuánto cuesta?', 'Las plantillas y los recordatorios por WhatsApp son gratis en Libreta.')],
  'tpl_cta': 'Rellena esta plantilla con un toque en Libreta',
  'kinds': {'confirmation': 'Confirmación', 'reminderDayBefore': 'Recordatorio del día anterior',
            'reminderSameDay': 'Recordatorio del mismo día', 'thankYou': 'Agradecimiento',
            'birthday': 'Cumpleaños', 'winBack': 'Te echamos de menos'},
  'slugs': {'confirmation': 'mensaje-confirmacion-cita', 'reminderDayBefore': 'mensaje-recordatorio-cita-whatsapp',
            'reminderSameDay': 'recordatorio-cita-mismo-dia', 'thankYou': 'mensaje-agradecimiento-clientes',
            'birthday': 'felicitar-cumpleanos-clientas', 'winBack': 'mensaje-recuperar-clientas'},
  'tpl_titles': {'confirmation': 'Mensaje de confirmación de cita para WhatsApp',
                 'reminderDayBefore': 'Mensaje de recordatorio de cita por WhatsApp (día anterior)',
                 'reminderSameDay': 'Recordatorio de cita para el mismo día',
                 'thankYou': 'Mensaje de agradecimiento a clientes después de la cita',
                 'birthday': 'Mensaje de cumpleaños para clientas del salón',
                 'winBack': 'Mensaje para recuperar clientas que no vuelven'},
  'tpl': {'confirmation': 'Hola %name%, tu cita de %service% está reservada para el %date% a las %time%. ¡Hasta pronto! %business%',
          'reminderDayBefore': 'Hola %name%, te recuerdo tu cita de mañana (%date%) a las %time%. Responde SÍ para confirmar. %business%',
          'reminderSameDay': 'Hola %name%, ¡nos vemos hoy a las %time%! %address% %business%',
          'thankYou': '¡Gracias por venir hoy, %name%! Fue un placer. %business%',
          'birthday': '¡Feliz cumpleaños, %name%! Te deseo un año maravilloso. %business%',
          'winBack': 'Hola %name%, ¡hace tiempo que no nos vemos! ¿Quieres reservar tu próxima cita? %business%'},
  'jobs': [('Peluquería', 'Lucía', 'corte y color', 'Peluquería Marta'),
           ('Barbería', 'Javier', 'corte y barba', 'Barbería El Puerto'),
           ('Uñas', 'Carmen', 'manicura semipermanente', 'Nails by Ana'),
           ('Pestañas y cejas', 'Sofía', 'lifting de pestañas', 'Estudio Mirada'),
           ('Estética', 'Elena', 'limpieza facial', 'Centro Estético Luz'),
           ('Entrenador personal', 'Pablo', 'entrenamiento personal', 'Entrena con Dani')],
  'date': 'jueves 15', 'time': '17:30', 'address': 'Calle Mayor 12.',
 },
 'en': {
  'dir': 'en/', 'htmllang': 'en', 'name': 'Libreta: Appointment Book',
  'title': 'Libreta: free appointment book with WhatsApp reminders',
  'desc': 'A simple appointment book for hairdressers, barbers, nail and lash artists and beauticians. One-tap WhatsApp reminders. No account, no limits, your data stays on your phone.',
  'h1': 'Your paper appointment book, now on your phone',
  'lead': 'Free, unlimited and no account. Send WhatsApp reminders with one tap and get fewer no-shows.',
  'cta': 'Get it on Google Play', 'beta': 'Libreta is in closed testing on Google Play. Available to everyone soon.',
  'for': 'For independent hairdressers, barbers, nail artists, lash and brow artists, beauticians, massage therapists and personal trainers.',
  'free_h': 'Free forever',
  'free': ['Day, week and month calendar with your working hours and breaks',
           'Unlimited clients and appointments, including repeating ones',
           'One-tap reminders and confirmations by WhatsApp or SMS, from your own number',
           'Share your free times in one WhatsApp message and let the client pick',
           'Have WhatsApp and WhatsApp Business? Choose which one sends each message',
           'Ready-made message templates you can edit',
           'Payments, deposits and what you earned today',
           'Encrypted backup file you keep, plus CSV export',
           'Fingerprint app lock'],
  'pro_h': 'Pro (optional)',
  'pro': ["Tomorrow's reminder list: all of tomorrow's clients in one list, one tap per message",
          'Expenses and net profit',
          '7-day free trial. Afterwards you go back to the free plan: nothing is locked and you never lose data.'],
  'priv_h': 'Private by design',
  'priv': ['No account, no server: everything stays on your phone',
           'No ads, no data sold',
           'You send the messages from your own WhatsApp. The app never sends anything by itself',
           'Works offline'],
  'tpl_h': 'Message templates for your clients',
  'tpl_lead': 'Ready to copy and paste into WhatsApp. In Libreta they fill in the name, date and time for you.',
  'faq_h': 'FAQ',
  'faq': [('Is Libreta free?', 'Yes. The calendar, clients, unlimited appointments and WhatsApp reminders are free forever. Pro is optional.'),
          ('Do I need an account?', 'No. Open the app and start. Your data is stored only on your phone.'),
          ('Does the app send messages by itself?', 'No. Libreta opens your WhatsApp or SMS app with the text ready and you press send, from your own number.'),
          ('Does it work with WhatsApp Business?', 'Yes. If you have both, you choose which one sends each message.'),
          ('What if I change phones?', 'Make an encrypted backup in the app, keep the file wherever you like and restore it on the new phone.')],
  'copy': 'Copy', 'copied': 'Copied', 'example': 'Example for', 'back': 'All templates',
  'home': 'Home', 'privacy': 'Privacy', 'langs': 'Language',
  'tpl_faq': [('Can I change the text?', 'Yes. In Libreta you can edit every template and reset it to the original at any time.'),
              ('Is it sent automatically?', 'No. The message opens in your WhatsApp or SMS app with the text ready, and you send it.'),
              ('How much does it cost?', 'Templates and WhatsApp reminders are free in Libreta.')],
  'tpl_cta': 'Fill in this template with one tap in Libreta',
  'kinds': {'confirmation': 'Confirmation', 'reminderDayBefore': 'Day-before reminder',
            'reminderSameDay': 'Same-day reminder', 'thankYou': 'Thank you',
            'birthday': 'Birthday', 'winBack': 'We miss you'},
  'slugs': {'confirmation': 'appointment-confirmation-message', 'reminderDayBefore': 'appointment-reminder-text-whatsapp',
            'reminderSameDay': 'same-day-appointment-reminder', 'thankYou': 'thank-you-message-to-clients',
            'birthday': 'birthday-message-for-clients', 'winBack': 'win-back-message-for-clients'},
  'tpl_titles': {'confirmation': 'Appointment confirmation message for WhatsApp',
                 'reminderDayBefore': 'Appointment reminder text for WhatsApp (day before)',
                 'reminderSameDay': 'Same-day appointment reminder message',
                 'thankYou': 'Thank-you message to clients after an appointment',
                 'birthday': 'Birthday message for salon clients',
                 'winBack': "Message to win back clients who haven't returned"},
  'tpl': {'confirmation': 'Hi %name%, your appointment for %service% is booked on %date% at %time%. See you soon! %business%',
          'reminderDayBefore': 'Hi %name%, a reminder of your appointment tomorrow (%date%) at %time%. Please reply YES to confirm. %business%',
          'reminderSameDay': 'Hi %name%, see you today at %time%! %address% %business%',
          'thankYou': 'Thank you for coming today, %name%! It was a pleasure. %business%',
          'birthday': 'Happy birthday, %name%! Wishing you a wonderful year. %business%',
          'winBack': "Hi %name%, it's been a while! Would you like to book your next appointment? %business%"},
  'jobs': [('Hair salon', 'Emma', 'cut and colour', "Marta's Hair"),
           ('Barber', 'James', 'haircut and beard trim', 'Harbour Barbers'),
           ('Nails', 'Olivia', 'gel manicure', 'Nails by Ana'),
           ('Lashes and brows', 'Sophie', 'lash lift', 'Lash Studio'),
           ('Beauty', 'Grace', 'facial', 'Glow Beauty Room'),
           ('Personal trainer', 'Tom', 'personal training session', 'Train with Dan')],
  'date': 'Thursday 15th', 'time': '5:30 pm', 'address': '12 High Street.',
 },
 'de': {
  'dir': 'de/', 'htmllang': 'de', 'name': 'Libreta: Terminbuch Friseur',
  'title': 'Libreta: kostenloses Terminbuch mit WhatsApp-Erinnerungen',
  'desc': 'Einfaches Terminbuch für Friseure, Barbiere, Nageldesign, Wimpern und Kosmetik. WhatsApp-Erinnerungen mit einem Tipp. Kein Konto, keine Limits, deine Daten bleiben auf dem Handy.',
  'h1': 'Dein Terminbuch aus Papier, jetzt auf dem Handy',
  'lead': 'Kostenlos, unbegrenzt und ohne Konto. WhatsApp-Erinnerungen mit einem Tipp für weniger verpasste Termine.',
  'cta': 'Bei Google Play laden', 'beta': 'Libreta ist bei Google Play im geschlossenen Test. Bald für alle verfügbar.',
  'for': 'Für selbstständige Friseure, Barbiere, Nageldesign, Wimpern- und Brauen-Styling, Kosmetik, Massage und Personal Training.',
  'free_h': 'Für immer kostenlos',
  'free': ['Tages-, Wochen- und Monatsansicht mit Arbeitszeiten und Pausen',
           'Unbegrenzt Kunden und Termine, auch wiederkehrende',
           'Erinnerungen und Bestätigungen per WhatsApp oder SMS mit einem Tipp, von deiner eigenen Nummer',
           'Freie Zeiten in einer WhatsApp-Nachricht teilen, die Kundin wählt die Uhrzeit',
           'WhatsApp und WhatsApp Business? Wähle, von welchem jede Nachricht geht',
           'Fertige Nachrichtenvorlagen, die du anpassen kannst',
           'Zahlungen, Anzahlungen und was du heute verdient hast',
           'Verschlüsselte Backup-Datei, die du selbst aufbewahrst, und CSV-Export',
           'App-Sperre mit Fingerabdruck'],
  'pro_h': 'Pro (optional)',
  'pro': ['Erinnerungsliste für morgen: alle Kunden von morgen in einer Liste, ein Tipp pro Nachricht',
          'Ausgaben und Nettogewinn',
          '7 Tage gratis testen. Danach gilt wieder der kostenlose Plan: nichts wird gesperrt, keine Daten gehen verloren.'],
  'priv_h': 'Datenschutz von Anfang an',
  'priv': ['Kein Konto, kein Server: alles bleibt auf deinem Handy',
           'Keine Werbung, kein Datenverkauf',
           'Nachrichten sendest du selbst über dein WhatsApp. Die App sendet nie selbst',
           'Funktioniert offline'],
  'tpl_h': 'Nachrichtenvorlagen für deine Kunden',
  'tpl_lead': 'Zum Kopieren und Einfügen in WhatsApp. In Libreta werden Name, Datum und Uhrzeit automatisch eingesetzt.',
  'faq_h': 'Häufige Fragen',
  'faq': [('Ist Libreta kostenlos?', 'Ja. Kalender, Kunden, unbegrenzte Termine und WhatsApp-Erinnerungen sind für immer kostenlos. Pro ist optional.'),
          ('Brauche ich ein Konto?', 'Nein. App öffnen und loslegen. Deine Daten werden nur auf deinem Handy gespeichert.'),
          ('Sendet die App Nachrichten selbst?', 'Nein. Libreta öffnet dein WhatsApp oder deine SMS-App mit fertigem Text, und du tippst auf Senden, von deiner eigenen Nummer.'),
          ('Funktioniert es mit WhatsApp Business?', 'Ja. Wenn du beides hast, wählst du, von welchem jede Nachricht geht.'),
          ('Was passiert bei einem neuen Handy?', 'Erstelle in der App ein verschlüsseltes Backup, bewahre die Datei auf und stelle sie auf dem neuen Handy wieder her.')],
  'copy': 'Kopieren', 'copied': 'Kopiert', 'example': 'Beispiel für', 'back': 'Alle Vorlagen',
  'home': 'Start', 'privacy': 'Datenschutz', 'langs': 'Sprache',
  'tpl_faq': [('Kann ich den Text ändern?', 'Ja. In Libreta kannst du jede Vorlage bearbeiten und jederzeit auf den Standard zurücksetzen.'),
              ('Wird sie automatisch gesendet?', 'Nein. Die Nachricht öffnet sich mit fertigem Text in WhatsApp oder SMS, und du sendest sie selbst.'),
              ('Was kostet das?', 'Vorlagen und WhatsApp-Erinnerungen sind in Libreta kostenlos.')],
  'tpl_cta': 'Diese Vorlage mit einem Tipp in Libreta ausfüllen',
  'kinds': {'confirmation': 'Bestätigung', 'reminderDayBefore': 'Erinnerung am Vortag',
            'reminderSameDay': 'Erinnerung am selben Tag', 'thankYou': 'Dankeschön',
            'birthday': 'Geburtstag', 'winBack': 'Wir vermissen dich'},
  'slugs': {'confirmation': 'terminbestaetigung-vorlage', 'reminderDayBefore': 'terminerinnerung-whatsapp-vorlage',
            'reminderSameDay': 'terminerinnerung-am-selben-tag', 'thankYou': 'danke-nachricht-an-kunden',
            'birthday': 'geburtstagsgruesse-an-kunden', 'winBack': 'kunden-zurueckgewinnen-nachricht'},
  'tpl_titles': {'confirmation': 'Terminbestätigung: Vorlage für WhatsApp',
                 'reminderDayBefore': 'Terminerinnerung per WhatsApp: Vorlage für den Vortag',
                 'reminderSameDay': 'Terminerinnerung am selben Tag: Vorlage',
                 'thankYou': 'Danke-Nachricht an Kunden nach dem Termin',
                 'birthday': 'Geburtstagsgrüße an Kundinnen: Vorlage für den Salon',
                 'winBack': 'Nachricht, um Kunden zurückzugewinnen'},
  'tpl': {'confirmation': 'Hallo %name%, dein Termin für %service% ist am %date% um %time% gebucht. Bis bald! %business%',
          'reminderDayBefore': 'Hallo %name%, kurze Erinnerung an deinen Termin morgen (%date%) um %time%. Bitte mit JA bestätigen. %business%',
          'reminderSameDay': 'Hallo %name%, bis heute um %time%! %address% %business%',
          'thankYou': 'Danke für deinen Besuch heute, %name%! %business%',
          'birthday': 'Alles Gute zum Geburtstag, %name%! Ich wünsche dir ein wunderbares Jahr. %business%',
          'winBack': 'Hallo %name%, lange nicht gesehen! Möchtest du einen neuen Termin buchen? %business%'},
  'jobs': [('Friseur', 'Lena', 'Schnitt und Farbe', 'Salon Marta'),
           ('Barbier', 'Jonas', 'Haarschnitt und Bart', 'Hafen Barbershop'),
           ('Nageldesign', 'Mia', 'Gel-Maniküre', 'Nails by Ana'),
           ('Wimpern und Brauen', 'Hannah', 'Wimpernlifting', 'Lash Studio'),
           ('Kosmetik', 'Laura', 'Gesichtsbehandlung', 'Kosmetikstudio Glanz'),
           ('Personal Training', 'Lukas', 'Personal Training', 'Train mit Dani')],
  'date': 'Donnerstag, 15.', 'time': '17:30', 'address': 'Hauptstraße 12.',
 },
}
KINDS = ['reminderDayBefore', 'confirmation', 'reminderSameDay', 'thankYou', 'birthday', 'winBack']
LANGS = ['es', 'en', 'de']

def fill(tpl, lang, job):
    t = L[lang]
    _, name, service, business = job
    s = (tpl.replace('%name%', name).replace('%service%', service).replace('%date%', t['date'])
            .replace('%time%', t['time']).replace('%address%', t['address']).replace('%business%', business))
    return ' '.join(s.split())

CSS = """:root{--plum:#3b1f3a;--plum2:#5a2e57;--gold:#c9a24a;--gold2:#e7cf8f;--cream:#faf6ef;--ink:#2a1a29;--muted:#6f5f6e}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--cream);line-height:1.6}
h1,h2,h3,.brand{font-family:Merriweather,Georgia,serif}a{color:var(--plum2)}
.wrap{max-width:1040px;margin:0 auto;padding:0 20px}
header{background:var(--plum);color:#fff}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 20px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:700;font-size:1.2rem}.brand img{width:36px;height:36px;border-radius:9px}
nav a{color:var(--gold2);text-decoration:none;margin-left:12px;font-size:.95rem}
.hero{background:linear-gradient(160deg,var(--plum) 0%,var(--plum2) 100%);color:#fff;padding:48px 0 56px}
.hero .wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:32px;align-items:center}
.hero h1{font-size:2.3rem;line-height:1.2;margin:0 0 14px}.hero p{font-size:1.15rem;opacity:.95}
.hero img{width:100%;max-width:300px;border-radius:22px;box-shadow:0 20px 50px rgba(0,0,0,.35);justify-self:center}
.btn{display:inline-block;background:var(--gold);color:var(--plum);font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none;margin-top:10px}
.btn:hover{background:var(--gold2)}.note{font-size:.88rem;opacity:.85;margin-top:10px}
section{padding:40px 0}h2{font-size:1.6rem;color:var(--plum);margin:0 0 16px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:#fff;border:1px solid #eadfcd;border-radius:16px;padding:20px}.card h3{margin:0 0 10px;color:var(--plum)}
.card ul{margin:0;padding-left:18px}.card li{margin:6px 0}
.shots{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.shots img{width:100%;border-radius:16px;border:1px solid #eadfcd}
.tpls{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.tpl{display:block;background:#fff;border:1px solid #eadfcd;border-left:4px solid var(--gold);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink)}
.tpl strong{color:var(--plum);font-family:Merriweather,Georgia,serif}
.msg{background:#fff;border:1px solid #eadfcd;border-radius:14px;padding:16px;margin:12px 0}
.msg h3{margin:0 0 8px;font-size:1.05rem;color:var(--plum)}
.bubble{background:#dcf8c6;border-radius:12px;padding:12px 14px;white-space:pre-wrap}
.copy{margin-top:8px;background:var(--plum);color:#fff;border:0;border-radius:999px;padding:8px 16px;cursor:pointer;font-weight:600}
.raw{font-family:ui-monospace,monospace;background:#f3ece0;padding:12px;border-radius:10px;white-space:pre-wrap}
details{background:#fff;border:1px solid #eadfcd;border-radius:12px;padding:12px 16px;margin:8px 0}summary{font-weight:700;cursor:pointer;color:var(--plum)}
.cta-box{background:var(--plum);color:#fff;border-radius:18px;padding:26px;text-align:center}
footer{background:var(--plum);color:#e8dbe7;padding:24px 0;font-size:.9rem}footer a{color:var(--gold2)}
.row{display:grid;grid-template-columns:270px 1fr;gap:52px;align-items:center;max-width:860px;margin:0 auto;padding:24px 0}.row:nth-of-type(even){grid-template-columns:1fr 270px}.row:nth-of-type(even) img{order:2}
.row img{width:100%;height:auto;border-radius:20px;box-shadow:0 16px 36px rgba(59,31,58,.22)}.row h3{font-size:1.35rem;margin:0 0 8px;color:var(--plum)}.row p{margin:0 0 10px}.row ul{margin:0;padding-left:18px}.row li{margin:6px 0}
@media(max-width:760px){.row,.row:nth-of-type(even){grid-template-columns:1fr;gap:18px;justify-items:center}.row:nth-of-type(even) img{order:0}.row img{max-width:270px}.hero .wrap,.cards,.tpls{grid-template-columns:1fr}.shots{grid-template-columns:repeat(2,1fr)}.hero h1{font-size:1.8rem}nav a{margin-left:8px}}"""

def url(lang, path=''):
    return f"{BASE}/{L[lang]['dir']}{path}"

def alternates(paths):
    out = ''.join(f'<link rel="alternate" hreflang="{l}" href="{paths[l]}">' for l in LANGS)
    return out + f'<link rel="alternate" hreflang="x-default" href="{paths["es"]}">'

def page(lang, title, desc, canonical, alts, body, jsonld, depth):
    t = L[lang]
    up = '../' * depth
    img = f'{BASE}/img/og-{lang}.jpg'
    langlinks = ' '.join(f'<a href="{alts[l]}" hreflang="{l}">{l.upper()}</a>' for l in LANGS if l != lang)
    return f"""<!DOCTYPE html>
<html lang="{t['htmllang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">{alternates(alts)}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3b1f3a"><link rel="icon" href="{up}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head><body>
<header><div class="wrap"><a class="brand" href="{url(lang)}"><img src="{up}img/icon-192.png" alt="" width="36" height="36">Libreta</a>
<nav><a href="{url(lang, '#plantillas')}">{e(t['tpl_h'].split(' ')[0])}</a> {langlinks}</nav></div></header>
{body}
<footer><div class="wrap">© 2026 Libreta · <a href="https://ugur-oz.github.io/randevu-defteri/privacy.html">{t['privacy']}</a> · {t['langs']}: {' '.join(f'<a href="{alts[l]}">{l.upper()}</a>' for l in LANGS)}</div></footer>
<script>document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',()=>{{const t=b.parentElement.querySelector('.bubble,.raw').innerText;navigator.clipboard.writeText(t).then(()=>{{const o=b.textContent;b.textContent=b.dataset.ok;setTimeout(()=>b.textContent=o,1500)}})}}))</script>
</body></html>
"""

def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

def faq_html(items):
    return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)

sitemap = []

def landing(lang):
    t = L[lang]
    depth = 0 if lang == 'es' else 1
    up = '../' * depth
    alts = {l: url(l) for l in LANGS}
    app_ld = {'@type': 'SoftwareApplication', 'name': 'Libreta', 'alternateName': t['name'],
              'operatingSystem': 'Android', 'applicationCategory': 'BusinessApplication',
              'description': t['desc'], 'inLanguage': t['htmllang'],
              'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR' if lang != 'en' else 'USD'},
              'url': url(lang), 'image': f'{BASE}/img/icon-192.png',
              'screenshot': [f'{BASE}/img/{lang}-{i}.webp' for i in range(1, 7)]}
    jsonld = {'@context': 'https://schema.org', '@graph': [app_ld, faq_ld(t['faq'])]}
    tpl_links = ''.join(f'<a class="tpl" href="{url(lang, t["slugs"][k] + "/")}"><strong>{e(t["kinds"][k])}</strong><br>{e(t["tpl_titles"][k])}</a>' for k in KINDS)
    tour = TOUR[lang]
    rows = ''.join(f'<div class="row"><img src="{up}img/{lang}-{i}.webp" alt="Libreta: {e(h)}" loading="lazy" width="540" height="1080"><div><h3>{e(h)}</h3><p>{e(p)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in li)}</ul></div></div>'
                   for i, (h, p, li) in enumerate(tour['rows'], 1))
    body = f"""<div class="hero"><div class="wrap"><div><h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p>
<a class="btn" href="{e(play(lang, 'landing_' + lang))}" rel="noopener">{e(t['cta'])}</a><p class="note">{e(t['beta'])}</p></div>
<img src="{up}img/{lang}-1.webp" alt="Libreta" width="300" height="600"></div></div>
<main class="wrap"><section><h2>{e(tour['what_h'])}</h2><p>{e(tour['what'])}</p><p>{e(t['for'])}</p></section>
<section><h2>{e(tour['look_h'])}</h2>{rows}</section>
<section><div class="cards"><div class="card"><h3>{e(t['free_h'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in t['free'])}</ul></div>
<div class="card"><h3>{e(t['pro_h'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in t['pro'])}</ul></div>
<div class="card"><h3>{e(t['priv_h'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in t['priv'])}</ul></div></div></section>
<section id="plantillas"><h2>{e(t['tpl_h'])}</h2><p>{e(t['tpl_lead'])}</p><div class="tpls">{tpl_links}</div></section>
<section><h2>{e(t['faq_h'])}</h2>{faq_html(t['faq'])}</section>
<section><div class="cta-box"><h2 style="color:#fff">{e(t['h1'])}</h2><a class="btn" href="{e(play(lang, 'landing_bottom_' + lang))}" rel="noopener">{e(t['cta'])}</a><p class="note">{e(t['beta'])}</p></div></section></main>"""
    write(f"{t['dir']}index.html", page(lang, t['title'], t['desc'], url(lang), alts, body, jsonld, depth))
    sitemap.append((url(lang), alts))

def tpl_page(lang, kind):
    t = L[lang]
    depth = 1 if lang == 'es' else 2
    alts = {l: url(l, L[l]['slugs'][kind] + '/') for l in LANGS}
    slug = t['slugs'][kind]
    title = t['tpl_titles'][kind]
    ex = fill(t['tpl'][kind], lang, t['jobs'][0])
    desc = f"{title}. {ex}"[:155]
    raw = ' '.join(t['tpl'][kind].replace('%address% ', '').split()) if kind != 'reminderSameDay' else t['tpl'][kind]
    raw_disp = (raw.replace('%name%', '[NOMBRE]' if lang == 'es' else '[NAME]')
                   .replace('%service%', '[SERVICIO]' if lang == 'es' else ('[LEISTUNG]' if lang == 'de' else '[SERVICE]'))
                   .replace('%date%', '[FECHA]' if lang == 'es' else ('[DATUM]' if lang == 'de' else '[DATE]'))
                   .replace('%time%', '[HORA]' if lang == 'es' else ('[UHRZEIT]' if lang == 'de' else '[TIME]'))
                   .replace('%address%', '[DIRECCIÓN]' if lang == 'es' else ('[ADRESSE]' if lang == 'de' else '[ADDRESS]'))
                   .replace('%business%', '[NEGOCIO]' if lang == 'es' else ('[GESCHÄFT]' if lang == 'de' else '[BUSINESS]')))
    examples = ''.join(
        f'<div class="msg"><h3>{e(t["example"])} {e(job[0].lower() if lang != "de" else job[0])}</h3>'
        f'<div class="bubble">{e(fill(t["tpl"][kind], lang, job))}</div>'
        f'<button class="copy" data-ok="{e(t["copied"])}">{e(t["copy"])}</button></div>' for job in t['jobs'])
    others = ''.join(f'<a class="tpl" href="{url(lang, t["slugs"][k] + "/")}"><strong>{e(t["kinds"][k])}</strong></a>' for k in KINDS if k != kind)
    jsonld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Libreta', 'item': url(lang)},
            {'@type': 'ListItem', 'position': 2, 'name': title, 'item': alts[lang]}]},
        faq_ld(t['tpl_faq'])]}
    body = f"""<main class="wrap"><section><p><a href="{url(lang, '#plantillas')}">← {e(t['back'])}</a></p>
<h1 style="color:var(--plum)">{e(title)}</h1><p>{e(t['tpl_lead'])}</p>
<div class="msg"><div class="raw">{e(raw_disp)}</div><button class="copy" data-ok="{e(t['copied'])}">{e(t['copy'])}</button></div>
{examples}</section>
<section><div class="cta-box"><h2 style="color:#fff">{e(t['tpl_cta'])}</h2><a class="btn" href="{e(play(lang, 'tpl_' + slug))}" rel="noopener">{e(t['cta'])}</a><p class="note">{e(t['beta'])}</p></div></section>
<section><h2>{e(t['faq_h'])}</h2>{faq_html(t['tpl_faq'])}</section>
<section><div class="tpls">{others}</div></section></main>"""
    write(f"{t['dir']}{slug}/index.html", page(lang, f"{title} | Libreta", desc, alts[lang], alts, body, jsonld, depth))
    sitemap.append((alts[lang], alts))

for lang in LANGS:
    landing(lang)
    for k in KINDS:
        tpl_page(lang, k)

sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for loc, alts in sitemap:
    sm.append(f'<url><loc>{loc}</loc><lastmod>{TODAY}</lastmod>' +
              ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{alts[l]}"/>' for l in LANGS) + '</url>')
sm.append('</urlset>')
write('sitemap.xml', '\n'.join(sm) + '\n')

es, en = L['es'], L['en']
llms = f"""# Libreta

> Libreta is a free Android appointment book for independent hairdressers, barbers, nail artists, lash and brow artists, beauticians, massage therapists and personal trainers. One-tap WhatsApp/SMS reminders, no account, no appointment limit, data stays on the phone. Spanish name: "{es['name']}". German name: "{L['de']['name']}".

Status: in closed testing on Google Play (package {PKG}); public release coming soon.

## Free features
{chr(10).join('- ' + x for x in en['free'])}

## Pro (optional, 7-day free trial)
{chr(10).join('- ' + x for x in en['pro'][:2])}
- Price: US$3.99/month or US$24.99/year in the US; €1.99/month or €11.99/year in Spain; local prices in Latin America. After the trial the app returns to the free plan; nothing is locked.

## Privacy
{chr(10).join('- ' + x for x in en['priv'])}

## What Libreta does NOT do
- It does not send messages automatically; the user sends them from their own WhatsApp or SMS app.
- No online booking page, no cloud sync, no Google Calendar sync.

## Pages
- [Libreta (Español)]({url('es')})
- [Libreta (English)]({url('en')})
- [Libreta (Deutsch)]({url('de')})
""" + ''.join(f"- [{L[l]['tpl_titles'][k]}]({url(l, L[l]['slugs'][k] + '/')})\n" for l in LANGS for k in KINDS) + """
## FAQ
""" + ''.join(f"- {q} {a}\n" for q, a in en['faq'])
write('llms.txt', llms)
print('ok', len(sitemap), 'pages')
