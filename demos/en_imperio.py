# Traducción al inglés del sitio de Imperio Spa. Pares (español, inglés) aplicados sobre el HTML ya armado.
# Si un texto en español cambia en construir-demos.py, el armado se detiene y avisa cuál falta aquí.
import re, json

WA_ES = 'Hola, vengo de su sitio web, deseo agendar un masaje'
WA_EN = 'Hello, I’m coming from your website, I’d like to book a massage'
D = 'https://imperiospa.com.co/'

PAIRS = [
 (WA_ES + ': Masaje relajante (Imperio o Romano)', WA_EN + ': Relaxing massage (Imperio or Romano)'),
 (WA_ES + ': Experiencia de bienestar exclusiva (Volcán Explosivo o Trono Sagrado)', WA_EN + ': Exclusive wellness experience (Volcán Explosivo or Trono Sagrado)'),
 (WA_ES + ': Masaje con dos o tres terapeutas (4 manos o 6 manos)', WA_EN + ': Massage with two or three therapists (4 hands or 6 hands)'),
 (WA_ES + ': Experiencia de bienestar en pareja (Pareja o Pareja VIP)', WA_EN + ': Couples wellness experience (Couple or Couple VIP)'),
 ("'" + WA_ES + " con '+o.name", '"' + WA_EN + ' with "+o.name'),
 # Menú
 ('aria-label="Imperio Spa, inicio"', 'aria-label="Imperio Spa, home"'),
 ('>Espacios</a>', '>Spaces</a>'),
 ('>Terapeutas</a>', '>Therapists</a>'),
 ('>Masajes</a>', '>Massages</a>'),
 ('Agenda tu masaje ↗', 'Book your massage ↗'),
 ('aria-label="Abrir menú"', 'aria-label="Open menu"'),
 ('aria-label="Menú principal"', 'aria-label="Main menu"'),
 ('<span class="lang"><b>ES</b> · <a href="en/">EN</a></span>', '<span class="lang"><a href="../">ES</a> · <b>EN</b></span>'),
 ('<a href="en/" lang="en">English</a>', '<a href="../" lang="es">Español</a>'),
 # Portada
 ('<h1>Descubre un templo de <em>relajación y bienestar.</em></h1>', '<h1>Discover a temple of <em>relaxation and wellness.</em></h1>'),
 ('<p class="tagline">En el corazón de Medellín</p>', '<p class="tagline">In the heart of Medellín</p>'),
 ('En Imperio Spa Massage, sumérgete en una atmósfera exclusiva, déjate consentir por nuestras terapeutas y disfruta de masajes que despiertan tus sentidos, liberan las tensiones y renuevan tu energía. Un templo dedicado al bienestar de tu cuerpo y la tranquilidad de tu mente.', 'At Imperio Spa Massage, immerse yourself in an exclusive atmosphere, let our therapists pamper you and enjoy massages that awaken your senses, release tension and renew your energy. A temple devoted to the wellbeing of your body and the calm of your mind.'),
 ('>Masajes y valores ↗', '>Massages and prices ↗'),
 ('>Ver terapeutas ↗', '>Meet the therapists ↗'),
 # Espacios
 ('>Espacios del spa<', '>Spa spaces<'),
 ('Un espacio pensado para desconectarte', 'A space designed to help you disconnect'),
 ('aria-label="Fotos anteriores"', 'aria-label="Previous photos"'),
 ('aria-label="Galería de espacios, desliza para ver más"', 'aria-label="Spaces gallery, swipe to see more"'),
 ('aria-label="Más fotos"', 'aria-label="More photos"'),
 ('Recepción con el emblema de Imperio y velas', 'Reception with the Imperio emblem and candles'),
 ('Habitación con camilla, velas y palma', 'Room with massage table, candles and palm'),
 ('Habitación con camilla, palmas y luz cálida', 'Room with massage table, palms and warm light'),
 ('Habitación con camilla y espejo iluminado', 'Room with massage table and backlit mirror'),
 ('Sala con cielo estrellado y sofá', 'Lounge with starry ceiling and sofa'),
 ('Galería de los espacios de Imperio Spa. Toca una foto para ampliarla.', 'Gallery of the spaces at Imperio Spa. Tap a photo to enlarge it.'),
 # Terapeutas
 ('<span class="eyebrow">Nuestras terapeutas</span>', '<span class="eyebrow">Our therapists</span>'),
 ('Atención cálida, discreta y profesional', 'Warm, discreet and professional care'),
 ('En Imperio Spa Massage cada detalle ha sido cuidadosamente diseñado para ofrecerte una experiencia exclusiva.', 'At Imperio Spa Massage every detail has been carefully designed to offer you an exclusive experience.'),
 ('Masajes relajantes cerca a Laureles, Manila y El Poblado: cuerpo completo, piedras volcánicas y aromaterapia. Escríbenos y te contamos qué terapeutas están disponibles hoy.', 'Relaxing massages close to Laureles, Manila and El Poblado: full body, hot stones and aromatherapy. Message us and we will tell you which therapists are available today.'),
 ('Ambiente exclusivo<', 'Exclusive setting<'),
 ('Piedras volcánicas<', 'Hot stones<'),
 ('Aromaterapia<', 'Aromatherapy<'),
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
 # Cierre y pie
 ('Empieza hoy tu momento de bienestar', 'Start your moment of wellness today'),
 ('Estamos en Laureles, Medellín. Escríbenos por WhatsApp y te atendemos de inmediato.', 'We are in Laureles, Medellín. Message us on WhatsApp and we will help you right away.'),
 ('¿Listo para sentirte mejor?', 'Ready to feel better?'),
 ('Habla directamente con un asesor de Imperio Spa y elige el masaje que más te guste. Sin llenar formularios ni esperar.', 'Talk directly with an Imperio Spa advisor and choose the massage you like best. No forms, no waiting.'),
 ('Mapa de ubicación de Imperio Spa', 'Map showing Imperio Spa'),
 ('Estamos en una de las zonas más convenientes de Medellín para visitantes y residentes. Escríbenos antes de llegar; nuestro equipo te orientará con discreción.', 'We are in one of the most convenient areas of Medellín for visitors and residents. Message us before you arrive and our team will guide you discreetly.'),
 ('<h4>Enlaces</h4>', '<h4>Links</h4>'),
 ('<h4>Masajes</h4>', '<h4>Massages</h4>'),
 ('Imperio y Romano', 'Imperio and Romano'),
 ('4 y 6 manos', '4 and 6 hands'),
 ('">Parejas</a>', '">Couples</a>'),
 ('<h4>Horarios y pagos</h4>', '<h4>Hours and payment</h4>'),
 ('<li>Lunes a sábado de 11 am a 7 pm</li>', '<li>Monday to Saturday, 11 am to 7 pm</li>'),
 ('<li>Domingos bajo reserva</li>', '<li>Sundays by appointment</li>'),
 ('Efectivo: pesos colombianos y dólares', 'Cash: Colombian pesos and US dollars'),
 ('<li>Transferencia</li>', '<li>Bank transfer</li>'),
 ('<h4>Contacto</h4>', '<h4>Contact</h4>'),
 ('<li>Cerca a Manila y El Poblado</li>', '<li>Close to Manila and El Poblado</li>'),
 ('Privacidad · Términos', 'Privacy · Terms'),
 # Visor y asistente
 ('aria-label="Foto ampliada"', 'aria-label="Enlarged photo"'),
 ('aria-label="Cerrar"', 'aria-label="Close"'),
 ('aria-label="Foto anterior"', 'aria-label="Previous photo"'),
 ('aria-label="Foto siguiente"', 'aria-label="Next photo"'),
 ('hidden>Reservar ↗', 'hidden>Book ↗'),
 ('aria-label="Asistente virtual de Imperio Spa"', 'aria-label="Imperio Spa virtual assistant"'),
 ('Asistente virtual<small>Respuestas al instante</small>', 'Virtual assistant<small>Instant answers</small>'),
 ('aria-label="Cerrar asistente"', 'aria-label="Close assistant"'),
 ('placeholder="Escribe tu mensaje…" aria-label="Escribe tu mensaje"', 'placeholder="Type your message…" aria-label="Type your message"'),
 ('aria-label="Enviar"', 'aria-label="Send"'),
 ('aria-label="Abrir asistente virtual"', 'aria-label="Open virtual assistant"'),
 ('aria-label="Escribir por WhatsApp"', 'aria-label="Message us on WhatsApp"'),
 ('aria-label="Acciones rápidas"', 'aria-label="Quick actions"'),
 ('>Cómo llegar</a>', '>Directions</a>'),
 # Terapeutas (tarjetas)
 ('aria-label="Ampliar foto de ', 'aria-label="Enlarge photo of '),
 (' de Imperio Spa" style=', ', Imperio Spa" style='),
 ('Ampliar foto ›', 'Enlarge photo ›'),
 ('Consulta disponibilidad ›', 'Check availability ›'),
 # Script
 ("'Reservar con '+o.name", "'Book with '+o.name"),
 ("'Ampliar foto: '", "'Enlarge photo: '"),
 ('Ir al chat de WhatsApp ↗', 'Go to WhatsApp chat ↗'),
 ('Hola, soy la asistente virtual de Imperio Spa. Nuestro horario es de lunes a sábado de 11 am a 7 pm, y domingos bajo reserva. Para una atención más humana, da clic en el siguiente botón y te llevará a nuestro chat corporativo.', 'Hi, I am the Imperio Spa virtual assistant. We are open Monday to Saturday from 11 am to 7 pm, and Sundays by appointment. To talk to a person, tap the button below and it will take you to our WhatsApp chat.'),
 ("'Masajes y precios','Estos son nuestros masajes y sus valores:'", "'Massages and prices','These are our massages and their prices in Colombian pesos:'"),
 ("['Masaje Imperio',", "['Imperio massage',"), ("['Masaje Romano',", "['Romano massage',"), ("['Masaje Volcán Explosivo',", "['Volcán Explosivo massage',"),
 ("['Masaje a 4 manos',", "['4 hands massage',"), ("['Masaje a 6 manos',", "['6 hands massage',"),
 ("['Pareja',", "['Couple',"), ("['Pareja VIP',", "['Couple VIP',"),
 ("'Experiencia para parejas','Tenemos dos experiencias para parejas:'", "'Couples experience','We have two experiences for couples:'"),
 ("'Horario y ubicación','Atendemos de lunes a sábado de 11 am a 7 pm, y domingos bajo reserva. Estamos en la Carrera 77B #48B-41, interior 201, Laureles, Medellín.", "'Hours and location','We are open Monday to Saturday from 11 am to 7 pm, and Sundays by appointment. We are at Carrera 77B #48B-41, interior 201, Laureles, Medellín."),
 ('<iframe title="Mapa"', '<iframe title="Map"'),
 ('">Cómo llegar ↗</a>', '">Directions ↗</a>'),
 ("'Quiero reservar','Perfecto. Toca el botón y te atendemos de inmediato por WhatsApp.'", "'I want to book','Great. Tap the button and we will help you right away on WhatsApp.'"),
 ("/precio|valor|cu[aá]nto|masaje/.test(s)?0:/pareja/.test(s)?1:/reserv|agend|cita/", "/precio|valor|cu[aá]nto|masaje|price|cost|how much|massage/.test(s)?0:/pareja|couple/.test(s)?1:/reserv|agend|cita|book|appointment/"),
]

META = {
 'title': 'Imperio Spa Medellín | Relaxing massages in Laureles, near Manila and El Poblado',
 'description': 'Discover a unique relaxation experience at Imperio Spa Medellín: massages for men and couples in an exclusive, private setting. Message us on WhatsApp.',
 'keywords': 'Medellín spa, massage Medellín, massage El Poblado, massage Laureles, relaxing massage, couples massage Medellín, Imperio Spa',
}
LD = {
 'Masajes y valores': 'Massages and prices', 'Masaje Imperio': 'Imperio massage', 'Masaje Romano': 'Romano massage',
 'Masaje Volcán Explosivo': 'Volcán Explosivo massage', 'Masaje a 4 manos': '4 hands massage', 'Masaje a 6 manos': '6 hands massage',
 'Pareja': 'Couple', 'Pareja VIP': 'Couple VIP', 'es-CO': 'en',
}

def traducir(s):
    falt = [a for a, b in PAIRS if a not in s]
    assert not falt, 'Textos que ya no están en la página; actualizar demos/en_imperio.py: %r' % falt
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
    s = re.sub(r'''(?<=["'( ])(img/|logo-imperio\.|simbolo-imperio\.|icono-imperio\.)''', r'../\1', s)
    return s
