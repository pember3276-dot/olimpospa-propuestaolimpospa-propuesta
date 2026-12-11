# Traducción al inglés del sitio de Thao Spa. Pares (español, inglés) aplicados sobre el HTML ya armado.
# Si un texto en español cambia en construir-demos.py, el armado se detiene y avisa cuál falta aquí.
import re, json

WA_ES = 'Hola, vengo de su sitio web, deseo agendar un masaje'
WA_EN = 'Hello, I’m coming from your website, I’d like to book a massage'
D = 'https://thaospa.com.co/'

PAIRS = [
 (WA_ES + ': Masaje relajante (Thao o Volcánico)', WA_EN + ': Relaxing massage (Thao or Volcánico)'),
 (WA_ES + ': Experiencia de bienestar exclusiva (Happy Explosivo o VIP Ritual Supremo)', WA_EN + ': Exclusive wellness experience (Happy Explosivo or VIP Ritual Supremo)'),
 (WA_ES + ': Masaje con dos o tres terapeutas (4 manos o 6 manos)', WA_EN + ': Massage with two or three therapists (4 hands or 6 hands)'),
 (WA_ES + ': Experiencia de bienestar en pareja (Pareja o Pareja VIP)', WA_EN + ': Couples wellness experience (Couple or Couple VIP)'),
 ("'" + WA_ES + " con '+o.name", '"' + WA_EN + ' with "+o.name'),
 # Menú
 ('aria-label="Thao Spa, inicio"', 'aria-label="Thao Spa, home"'),
 ('>Espacios</a>', '>Spaces</a>'),
 ('>Terapeutas</a>', '>Therapists</a>'),
 ('>Masajes</a>', '>Massages</a>'),
 ('>Reseñas</a>', '>Reviews</a>'),
 ('Agenda tu masaje ↗', 'Book your massage ↗'),
 ('aria-label="Abrir menú"', 'aria-label="Open menu"'),
 ('aria-label="Menú principal"', 'aria-label="Main menu"'),
 ('<span class="lang"><b>ES</b> · <a href="en/">EN</a></span>', '<span class="lang"><a href="../">ES</a> · <b>EN</b></span>'),
 ('<a href="en/" lang="en">English</a>', '<a href="../" lang="es">Español</a>'),
 # Portada
 ('<h1>Un refugio de bienestar <em>para cuerpo y mente.</em></h1>', '<h1>A wellness retreat <em>for body and mind.</em></h1>'),
 ('Una experiencia inigualable en un entorno de lujo y confort', 'An unmatched experience in a setting of luxury and comfort'),
 ('Masajes relajantes en Medellín, cerca a Laureles, Manila y El Poblado. Cuerpo completo, piedras volcánicas y aromaterapia con terapeutas profesionales.', 'Relaxing massages in Medellín, close to Laureles, Manila and El Poblado. Full body, hot stones and aromatherapy with professional therapists.'),
 ('>Masajes y valores ↗', '>Massages and prices ↗'),
 ('>Ver terapeutas ↗', '>Meet the therapists ↗'),
 # Espacios
 ('>Espacios del spa<', '>Spa spaces<'),
 ('Hay espacios que se visitan. Otros se sienten.', 'Some spaces you visit. Others you feel.'),
 ('aria-label="Fotos anteriores"', 'aria-label="Previous photos"'),
 ('aria-label="Galería de espacios, desliza para ver más"', 'aria-label="Spaces gallery, swipe to see more"'),
 ('aria-label="Más fotos"', 'aria-label="More photos"'),
 ('Habitación con dos camillas y luz cálida', 'Room with two massage tables and warm light'),
 ('Pasillo con plantas y luz indirecta', 'Hallway with plants and soft lighting'),
 ('Habitación con camilla, espejo y plantas', 'Room with massage table, mirror and plants'),
 ('Habitación con camilla y velas', 'Room with massage table and candles'),
 ('Habitación con camilla y palma', 'Room with massage table and palm'),
 ('Galería de las habitaciones de Thao Spa. Toca una foto para ampliarla.', 'Gallery of the rooms at Thao Spa. Tap a photo to enlarge it.'),
 # Terapeutas
 ('<span class="eyebrow">Nuestras terapeutas</span>', '<span class="eyebrow">Our therapists</span>'),
 ('Déjate llevar por una experiencia de relajación y bienestar en Medellín', 'Let yourself go with a relaxation and wellness experience in Medellín'),
 ('En Thao Spa Massage hemos creado un refugio de tranquilidad donde la armonía, la delicadeza y el confort se unen para renovarte.', 'At Thao Spa Massage we have created a retreat of calm where harmony, gentleness and comfort come together to renew you.'),
 ('Déjate envolver por un ambiente de inspiración zen y disfruta de masajes diseñados para desconectar de la rutina, liberar el estrés y recuperar el equilibrio entre cuerpo y mente.', 'Unwind in a Zen-inspired setting and enjoy massages designed to disconnect from routine, release stress and restore the balance between body and mind.'),
 ('Inspiración zen<', 'Zen inspiration<'),
 ('Piedras volcánicas<', 'Hot stones<'),
 ('Entorno de lujo<', 'Luxury setting<'),
 ('Escríbenos por WhatsApp →', 'Message us on WhatsApp →'),
 ('aria-label="Reproducir video"', 'aria-label="Play video"'),
 # Masajes
 ('Masajes relajantes Medellín</span>', 'Relaxing massages in Medellín</span>'),
 ('Elige tu experiencia<', 'Choose your experience<'),
 ('<p>Todos los masajes incluyen bebida de bienvenida y ducha al inicio y al final.</p>', '<p>Every massage includes a welcome drink and a shower before and after. Prices in Colombian pesos (COP).</p>'),
 ('Bebida de bienvenida y ducha al inicio y al final</span>', 'Welcome drink and shower before and after</span>'),
 ('<h3>Masaje relajante</h3>', '<h3>Relaxing massage</h3>'),
 ('Un masaje privado pensado para liberar tensión acumulada y recuperar una sensación de calma.', 'A private massage designed to release built-up tension and bring back a sense of calm.'),
 ('<h3>Experiencia de bienestar exclusiva</h3>', '<h3>Exclusive wellness experience</h3>'),
 ('Una experiencia inmersiva de bienestar, con movimiento suave y atención en un espacio privado.', 'An immersive wellness experience with gentle movement and personal attention in a private space.'),
 ('<h3>Masaje con dos o tres terapeutas</h3>', '<h3>Massage with two or three therapists</h3>'),
 ('Dos o tres terapeutas trabajan en armonía para ofrecer una experiencia de masaje más envolvente.', 'Two or three therapists work in harmony for a more enveloping massage experience.'),
 ('<h3>Experiencia de bienestar en pareja</h3>', '<h3>Couples wellness experience</h3>'),
 ('Un momento para compartir, conectar y hacer una pausa juntos en un entorno tranquilo.', 'A moment to share, connect and pause together in a calm setting.'),
 ('<i>4 manos</i>', '<i>4 hands</i>'), ('<i>6 manos</i>', '<i>6 hands</i>'),
 ('<i>Pareja</i>', '<i>Couple</i>'), ('<i>Pareja VIP</i>', '<i>Couple VIP</i>'),
 ('Consultar disponibilidad →', 'Check availability →'),
 # Reseñas
 ('>Reseñas de Google<', '>Google reviews<'),
 ('La confianza de miles de clientes en Medellín', 'Trusted by thousands of clients in Medellín'),
 ('Calificación “Excelente” en Google, con base en 23 reseñas.', 'Rated “Excellent” on Google, based on 23 reviews.'),
 ('aria-label="5 de 5"', 'aria-label="5 out of 5"'),
 ('Fui con mi pareja y nos pareció genial, el lugar está impecable, se puede pagar con transferencia y el masaje es excelente.', 'I went with my partner and we loved it. The place is spotless, you can pay by bank transfer and the massage is excellent.'),
 ('Un lugar muy agradable con cómodas instalaciones, el trabajo es muy profesional, totalmente recomendado.', 'A very pleasant place with comfortable facilities. The work is very professional, fully recommended.'),
 ('Excelente servicio, impecable lugar.', 'Excellent service, spotless place.'),
 ('<small>Reseña en Google</small>', '<small>Google review, translated from Spanish</small>'),
 # Cierre y pie
 ('Empieza hoy tu momento de bienestar', 'Start your moment of wellness today'),
 ('Estamos en Medellín. Escríbenos por WhatsApp y te atendemos de inmediato.', 'We are in Medellín. Message us on WhatsApp and we will help you right away.'),
 ('¿Listo para sentirte mejor?', 'Ready to feel better?'),
 ('Habla directamente con un asesor de Thao Spa y elige el masaje que más te guste. Sin llenar formularios ni esperar.', 'Talk directly with a Thao Spa advisor and choose the massage you like best. No forms, no waiting.'),
 ('Mapa de ubicación de Thao Spa', 'Map showing Thao Spa'),
 ('Thao Spa · Ver en Google Maps', 'Thao Spa · View on Google Maps'),
 ('Estamos en una de las zonas más convenientes de Medellín para visitantes y residentes. Escríbenos antes de llegar; nuestro equipo te orientará con discreción.', 'We are in one of the most convenient areas of Medellín for visitors and residents. Message us before you arrive and our team will guide you discreetly.'),
 ('<h4>Enlaces</h4>', '<h4>Links</h4>'),
 ('<h4>Masajes</h4>', '<h4>Massages</h4>'),
 ('Thao y Volcánico', 'Thao and Volcánico'),
 ('4 y 6 manos', '4 and 6 hands'),
 ('">Parejas</a>', '">Couples</a>'),
 ('<h4>Horarios y pagos</h4>', '<h4>Hours and payment</h4>'),
 ('<li>Lunes a sábado de 11 am a 7 pm</li>', '<li>Monday to Saturday, 11 am to 7 pm</li>'),
 ('<li>Domingos bajo reserva</li>', '<li>Sundays by appointment</li>'),
 ('Efectivo: pesos colombianos y dólares', 'Cash: Colombian pesos and US dollars'),
 ('<li>Transferencia</li>', '<li>Bank transfer</li>'),
 ('<h4>Contacto</h4>', '<h4>Contact</h4>'),
 ('<li>Cerca a Laureles, Manila y El Poblado</li>', '<li>Close to Laureles, Manila and El Poblado</li>'),
 ('Privacidad · Términos', 'Privacy · Terms'),
 # Visor y asistente
 ('aria-label="Foto ampliada"', 'aria-label="Enlarged photo"'),
 ('aria-label="Cerrar"', 'aria-label="Close"'),
 ('aria-label="Foto anterior"', 'aria-label="Previous photo"'),
 ('aria-label="Foto siguiente"', 'aria-label="Next photo"'),
 ('hidden>Reservar ↗', 'hidden>Book ↗'),
 ('aria-label="Asistente virtual de Thao Spa"', 'aria-label="Thao Spa virtual assistant"'),
 ('Asistente virtual<small>Respuestas al instante</small>', 'Virtual assistant<small>Instant answers</small>'),
 ('aria-label="Cerrar asistente"', 'aria-label="Close assistant"'),
 ('placeholder="Escribe tu mensaje…" aria-label="Escribe tu mensaje"', 'placeholder="Type your message…" aria-label="Type your message"'),
 ('aria-label="Enviar"', 'aria-label="Send"'),
 ('aria-label="Abrir asistente virtual"', 'aria-label="Open virtual assistant"'),
 ('aria-label="Escribir por WhatsApp"', 'aria-label="Message us on WhatsApp"'),
 ('aria-label="Acciones rápidas"', 'aria-label="Quick actions"'),
 ('>Cómo llegar</a>', '>Directions</a>'),
 # Terapeutas (tarjetas)
 ('aria-label="Ampliar foto de Terapeuta ', 'aria-label="Enlarge photo of Therapist '),
 (' de Thao Spa" style=', ', Thao Spa" style='),
 ('data-n="Terapeuta ', 'data-n="Therapist '),
 ('alt="Terapeuta ', 'alt="Therapist '),
 ('<b>Terapeuta ', '<b>Therapist '),
 ('Ampliar foto ›', 'Enlarge photo ›'),
 # Script
 ("'Reservar con '+o.name", "'Book with '+o.name"),
 ("'Ampliar foto: '", "'Enlarge photo: '"),
 ('Ir al chat de WhatsApp ↗', 'Go to WhatsApp chat ↗'),
 ('Hola, soy la asistente virtual de Thao Spa. Nuestro horario es de lunes a sábado de 11 am a 7 pm, y domingos bajo reserva. Para una atención más humana, da clic en el siguiente botón y te llevará a nuestro chat corporativo.', 'Hi, I am the Thao Spa virtual assistant. We are open Monday to Saturday from 11 am to 7 pm, and Sundays by appointment. To talk to a person, tap the button below and it will take you to our WhatsApp chat.'),
 ("'Masajes y precios','Estos son nuestros masajes y sus valores:'", "'Massages and prices','These are our massages and their prices in Colombian pesos:'"),
 ("['Masaje Thao',", "['Thao massage',"), ("['Masaje Volcánico',", "['Volcánico massage',"), ("['Masaje Happy Explosivo',", "['Happy Explosivo massage',"),
 ("['Masaje a 4 manos',", "['4 hands massage',"), ("['Masaje a 6 manos',", "['6 hands massage',"),
 ("['Pareja',", "['Couple',"), ("['Pareja VIP',", "['Couple VIP',"),
 ("'Experiencia para parejas','Tenemos dos experiencias para parejas:'", "'Couples experience','We have two experiences for couples:'"),
 ("'Horario y ubicación','Atendemos de lunes a sábado de 11 am a 7 pm, y domingos bajo reserva. Estamos en Medellín, cerca a laureles, manila y el poblado. Escríbenos y te enviamos la ubicación exacta.'", "'Hours and location','We are open Monday to Saturday from 11 am to 7 pm, and Sundays by appointment. We are in Medellín, close to Laureles, Manila and El Poblado. Message us and we will send you the exact location.'"),
 ("'Quiero reservar','Perfecto. Toca el botón y te atendemos de inmediato por WhatsApp.'", "'I want to book','Great. Tap the button and we will help you right away on WhatsApp.'"),
 ("/precio|valor|cu[aá]nto|masaje/.test(s)?0:/pareja/.test(s)?1:/reserv|agend|cita/", "/precio|valor|cu[aá]nto|masaje|price|cost|how much|massage/.test(s)?0:/pareja|couple/.test(s)?1:/reserv|agend|cita|book|appointment/"),
]

META = {
 'title': 'Thao Spa Medellín | Relaxing massages near Laureles, Manila and El Poblado',
 'description': 'Relaxing massages in Medellín for men and couples: full body, hot stones and aromatherapy in a private, Zen-inspired setting. Message us on WhatsApp.',
 'keywords': 'Medellín spa, massage Medellín, massage El Poblado, massage Laureles, relaxing massage, couples massage Medellín, Thao Spa',
}
LD = {
 'Masajes y valores': 'Massages and prices', 'Masaje Thao': 'Thao massage', 'Masaje Volcánico': 'Volcánico massage',
 'Masaje Happy Explosivo': 'Happy Explosivo massage', 'Masaje a 4 manos': '4 hands massage', 'Masaje a 6 manos': '6 hands massage',
 'Pareja': 'Couple', 'Pareja VIP': 'Couple VIP', 'es-CO': 'en',
}

def traducir(s):
    falt = [a for a, b in PAIRS if a not in s]
    assert not falt, 'Textos que ya no están en la página; actualizar demos/en_thao.py: %r' % falt
    for a, b in PAIRS: s = s.replace(a, b)
    s = s.replace(WA_ES, WA_EN)
    s = s.replace('<html lang="es">', '<html lang="en">', 1)
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % META['title'], s, count=1)
    meta = dict(META); meta['og:title'] = META['title']; meta['og:description'] = META['description']
    for k, v in meta.items():
        if k == 'title': continue
        s, n = re.subn(r'(<meta (?:name|property)="%s" content=")[^"]*"' % re.escape(k), lambda m: m.group(1) + v + '"', s); assert n == 1, k
    for a, b in [('<meta property="og:locale" content="es_CO">', '<meta property="og:locale" content="en_US">'),
                 ('<link rel="canonical" href="%s">' % D, '<link rel="canonical" href="%sen/">' % D),
                 ('<meta property="og:url" content="%s">' % D, '<meta property="og:url" content="%sen/">' % D)]:
        assert a in s, a; s = s.replace(a, b)
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    def tr(o):
        if isinstance(o, dict): return {k: tr(v) for k, v in o.items()}
        if isinstance(o, list): return [tr(v) for v in o]
        if isinstance(o, str) and o in LD: return LD[o]
        return o
    j = tr(json.loads(m.group(2)))
    for g in j['@graph']:
        if g.get('@type') == 'DaySpa': g['description'] = META['description']; g['contactPoint']['availableLanguage'] = ['es', 'en']
        if g.get('@type') == 'WebSite': g['url'] = D + 'en/'; g['@id'] = D + 'en/#sitio'
    s = s[:m.start(2)] + '\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n' + s[m.end(2):]
    # La página vive en /en/: los recursos están un nivel arriba
    s = re.sub(r'''(?<=["'( ])(img/|logo-thao\.)''', r'../\1', s)
    return s
