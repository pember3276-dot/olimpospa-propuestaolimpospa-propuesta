#!/usr/bin/env python3
"""Genera los demos de rediseño de Imperio Spa y Thao Spa a partir de la base de Olimpo (v4-2).

Uso:  python3 demos/construir-demos.py     (desde la raíz del repositorio)
Salida: imperio/index.html y thao/index.html
Son maquetas con noindex. Los datos salen del sitio actual de cada marca (dic 2026).
"""
import json, re, pathlib, html, sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "v4-2" / "index.html").read_text(encoding="utf-8")

CSS = re.search(r"<style>(.*?)</style>", SRC, re.S).group(1)
SYMBOLS = re.search(r'(<svg width="0" height="0".*?</svg>)', SRC, re.S).group(1)
JS = re.search(r"<script>\n(\(function\(\)\{.*?)</script>\n</body>", SRC, re.S).group(1)

U = "https://images.unsplash.com/photo-%s?w=%d&q=70&auto=format&fit=crop"
T = "https://thaospa.com.co/wp-content/uploads/2025/09/"


def rgb(h):
    h = h.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


BRANDS = {
    "imperio": dict(
        real=True, en=True,
        name="Imperio Spa", full="Imperio Spa Medellín", domain="imperiospa.com.co",
        title="Imperio Spa Medellín | Masajes relajantes en Laureles",
        desc="Descubre una experiencia de relajación única en Imperio Spa Medellín: masajes para hombres y parejas en un ambiente exclusivo y privado. Escríbenos por WhatsApp.",
        keywords="spa Medellín, spa medellin, masajes Manila, masajes Poblado, masajes Medellín, spa Laureles, masajes relajantes, bienestar Medellín, Imperio Spa",
        fonts="Rubik:wght@400;500;600;700",
        head='"Rubik","Helvetica Neue",Arial,sans-serif', serif='"Rubik","Helvetica Neue",Arial,sans-serif', body='"Rubik",system-ui,-apple-system,"Segoe UI",sans-serif',
        c=dict(ink="#0F1720", ink2="#1F2D3D", gold="#D4AF37", goldhi="#E3C55E", golddeep="#8A6D14", salvia="#959094",
               bg="#FAF6FB", card="#FFFFFF", sand="#EFE8F1", line="#E2D9E5", muted="#5C5960", text="#343A40",
               lite="#DDE2E8", strip="#F1EAF3", chip="#FBF3D9", g1="#FFFFFF", g2="#F3ECF5", lb="8,13,19"),
        icon="icono-imperio.png",
        phone="573012295396", phone_h="+57 301 229 5396",
        addr="Carrera 77B #48B-41, interior 201", zone="Laureles, Medellín", addr_ok=True, geo=(6.260046, -75.594442), map_q="Carrera 77B #48B-41, Laureles, Medellín",
        hours=("11:00", "19:00"), hours_h="Lunes a sábado de 11 am a 7 pm", sunday="Domingos bajo reserva",
        pay=["Efectivo: pesos colombianos y dólares", "Transferencia"], pay_ld="Cash, Bank transfer",
        ig="https://www.instagram.com/imperiospa.med", tt="https://www.tiktok.com/@imperiospa_",
        logo_html='<span class="lg"><img class="sym" src="simbolo-imperio.png" alt="" width="200" height="194"><img class="wd" src="logo-imperio.png" alt="Imperio" width="400" height="72"></span>',
        hero_img="img/espacio-1.webp", hero_pos="50% 62%",
        h1="Descubre un templo de <em>relajación y bienestar.</em>",
        tagline="En el corazón de Medellín",
        sub="En Imperio Spa Massage, sumérgete en una atmósfera exclusiva, déjate consentir por nuestras terapeutas y disfruta de masajes que liberan las tensiones y renuevan tu energía. Un templo dedicado al bienestar de tu cuerpo y la tranquilidad de tu mente.",
        gal_title="Un espacio pensado para desconectarte",
        gallery=[("img/espacio-2.webp", "Recepción con el emblema de Imperio y velas"), ("img/espacio-1.webp", "Habitación con camilla, velas y palma"),
                 ("img/espacio-3.webp", "Habitación con camilla, palmas y luz cálida"), ("img/espacio-4.webp", "Habitación con camilla y espejo iluminado"),
                 ("img/espacio-5.webp", "Sala con cielo estrellado y sofá")],
        gal_note="Galería de los espacios de Imperio Spa.",
        team_eyebrow="Nuestras terapeutas", team_h2="Atención cálida, discreta y profesional",
        team_p=["En Imperio Spa Massage cada detalle ha sido cuidadosamente diseñado para ofrecerte una experiencia exclusiva.",
                "Masajes relajantes cerca a Laureles, Manila y El Poblado: cuerpo completo, piedras volcánicas y aromaterapia. Escríbenos y te contamos qué terapeutas están disponibles hoy."],
        team=[("Camila", "terapeuta-1", "50% 0%"), ("Celeste", "terapeuta-2", "50% 12%"), ("Manu", "terapeuta-3", "50% 8%"),
              ("Sara", "terapeuta-4", "50% 10%"), ("Gaby", "terapeuta-5", "50% 45%")],
        icons=[("i-wreath", "Ambiente exclusivo"), ("i-stones", "Piedras volcánicas"), ("i-lotus", "Aromaterapia")],
        pill="Bebida de bienvenida y ducha al inicio y al final",
        svc_note="Todos los masajes incluyen bebida de bienvenida y ducha al inicio y al final.",
        cards=[
            ("i-lotus", "Masaje relajante", "Un masaje privado pensado para liberar tensión acumulada y recuperar una sensación de calma.", [("Imperio", "$160.000"), ("Romano", "$190.000")]),
            ("i-stones", "Experiencia de bienestar exclusiva", "Una experiencia inmersiva de bienestar, con movimiento suave y atención en un espacio privado.", [("Volcán Explosivo", "$220.000"), ("Trono Sagrado", "$350.000")]),
            ("i-people", "Masaje con dos o tres terapeutas", "Dos o tres terapeutas trabajan en armonía para ofrecer una experiencia de masaje más envolvente.", [("4 manos", "$320.000"), ("6 manos", "$430.000")]),
            ("i-hearts", "Experiencia de bienestar en pareja", "Un momento para compartir, conectar y hacer una pausa juntos en un entorno tranquilo.", [("Pareja", "$220.000"), ("Pareja VIP", "$320.000")]),
        ],
        offers=[("Masaje Imperio", 160000), ("Masaje Romano", 190000), ("Masaje Volcán Explosivo", 220000), ("Trono Sagrado", 350000),
                ("Masaje a 4 manos", 320000), ("Masaje a 6 manos", 430000), ("Pareja", 220000), ("Pareja VIP", 320000)],
        reviews=None,
        includes=None,
        foot_p="Estamos en una de las zonas más convenientes de Medellín para visitantes y residentes. Escríbenos antes de llegar; nuestro equipo te orientará con discreción.",
        foot_svc=["Imperio y Romano", "Volcán Explosivo", "Trono Sagrado", "4 y 6 manos", "Parejas"],
        near="Cerca a Manila y El Poblado",
    ),
    "thao": dict(
        real=True, en=True,
        name="Thao Spa", full="Thao Spa Medellín", domain="thaospa.com.co",
        title="Thao Spa Medellín | Masajes relajantes en Belén",
        desc="Masajes relajantes en Medellín para hombres y parejas: cuerpo completo, piedras volcánicas y aromaterapia en un ambiente zen y privado. Escríbenos por WhatsApp.",
        keywords="spa Medellín, spa medellin, masajes Manila, masajes Poblado, masajes Medellín, spa Laureles, masajes relajantes, bienestar Medellín, Thao Spa",
        fonts="Montserrat+Alternates:wght@500;600;700&family=Montserrat:wght@500;600;700&family=Manrope:wght@400;500;600",
        head='"Montserrat Alternates","Helvetica Neue",Arial,sans-serif', serif='"Montserrat","Helvetica Neue",Arial,sans-serif', body='"Manrope",system-ui,-apple-system,"Segoe UI",sans-serif',
        c=dict(ink="#0F1720", ink2="#1F2D3D", gold="#D4AF37", goldhi="#E6C866", golddeep="#876A10", salvia="#B8C4D1",
               bg="#F6F7F9", card="#FFFFFF", sand="#E9EDF2", line="#D9DFE7", muted="#54595F", text="#333D49",
               lite="#DCE3EB", strip="#ECEFF3", chip="#FBF3D9", g1="#FFFFFF", g2="#EDF1F6", lb="8,13,19"),
        icon="logo-thao.png",
        phone="573009977124", phone_h="+57 300 997 7124",
        addr="Carrera 66B #30B-42", zone="Belén, Medellín", barrio="Belén", addr_ok=True, geo=(6.2333362, -75.5872034),
        hours=("11:00", "19:00"), hours_h="Lunes a sábado de 11 am a 7 pm", sunday="Domingos bajo reserva",
        pay=["Efectivo: pesos colombianos y dólares", "Transferencia", "Tarjeta"], pay_ld="Cash, Bank transfer, Credit Card, Debit Card",
        ig="https://www.instagram.com/thao.med", tt="https://tiktok.com/@thaospa_",
        logo_html='<img src="logo-thao.webp" alt="Thao" width="300" height="239">',
        hero_img="img/espacio-4.webp", hero_pos="50% 62%",
        h1="Un refugio de bienestar <em>para cuerpo y mente.</em>",
        tagline="Una experiencia inigualable en un entorno de lujo y confort",
        sub="Masajes relajantes en Medellín, cerca a Laureles, Manila y El Poblado. Cuerpo completo, piedras volcánicas y aromaterapia con terapeutas profesionales.",
        gal_title="Hay espacios que se visitan. Otros se sienten.",
        gallery=[("img/espacio-2.webp", "Habitación con dos camillas y luz cálida"), ("img/espacio-1.webp", "Pasillo con plantas y luz indirecta"),
                 ("img/espacio-3.webp", "Habitación con camilla, espejo y plantas"), ("img/espacio-4.webp", "Habitación con camilla y velas"),
                 ("img/espacio-5.webp", "Habitación con camilla y palma")],
        gal_note="Galería de las habitaciones de Thao Spa.",
        team_eyebrow="Nuestras terapeutas", team_h2="Déjate llevar por una experiencia de relajación y bienestar en Medellín",
        team_p=["En Thao Spa Massage hemos creado un refugio de tranquilidad donde la armonía, la delicadeza y el confort se unen para renovarte.",
                "Déjate envolver por un ambiente de inspiración zen y disfruta de masajes diseñados para desconectar de la rutina, liberar el estrés y recuperar el equilibrio entre cuerpo y mente."],
        team=[("Karol", "terapeuta-3", "50% 12%"), ("Wendy", "terapeuta-5", "50% 10%"), ("Helen", "terapeuta-4", "60% 8%"),
              ("Nataly", "terapeuta-2", "50% 10%"), ("Sara", "terapeuta-6", "50% 8%"), ("Valery", "terapeuta-1", "40% 22%")],
        icons=[("i-lotus", "Inspiración zen"), ("i-stones", "Piedras volcánicas"), ("i-wreath", "Entorno de lujo")],
        pill="Bebida de bienvenida y ducha al inicio y al final",
        svc_note="Todos los masajes incluyen bebida de bienvenida y ducha al inicio y al final.",
        cards=[
            ("i-lotus", "Masaje relajante", "Un masaje privado pensado para liberar tensión acumulada y recuperar una sensación de calma.", [("Thao", "$160.000"), ("Volcánico", "$190.000")]),
            ("i-stones", "Experiencia de bienestar exclusiva", "Una experiencia inmersiva de bienestar, con movimiento suave y atención en un espacio privado.", [("Happy Explosivo", "$220.000"), ("VIP Ritual Supremo", "$350.000")]),
            ("i-people", "Masaje con dos o tres terapeutas", "Dos o tres terapeutas trabajan en armonía para ofrecer una experiencia de masaje más envolvente.", [("4 manos", "$320.000"), ("6 manos", "$430.000")]),
            ("i-hearts", "Experiencia de bienestar en pareja", "Un momento para compartir, conectar y hacer una pausa juntos en un entorno tranquilo.", [("Pareja", "$220.000"), ("Pareja VIP", "$320.000")]),
        ],
        offers=[("Masaje Thao", 160000), ("Masaje Volcánico", 190000), ("Masaje Happy Explosivo", 220000), ("VIP Ritual Supremo", 350000),
                ("Masaje a 4 manos", 320000), ("Masaje a 6 manos", 430000), ("Pareja", 220000), ("Pareja VIP", 320000)],
        rev_title="La confianza de miles de clientes en Medellín",
        reviews=None,
        includes=None,
        foot_p="Estamos en una de las zonas más convenientes de Medellín para visitantes y residentes. Escríbenos antes de llegar; nuestro equipo te orientará con discreción.",
        foot_svc=["Thao y Volcánico", "Happy Explosivo", "VIP Ritual Supremo", "4 y 6 manos", "Parejas"],
        near="Cerca a Laureles, Manila y El Poblado",
    ),
}

EXTRA_CSS = """
/* Ajustes propios de los demos */
.draft{position:relative;z-index:31;font-size:.78rem;line-height:1.4}
.wm{display:inline-flex;align-items:center;gap:10px;font-family:var(--head);font-weight:600;letter-spacing:.22em;font-size:1.15rem;color:var(--gold)}
.wm svg{width:30px;height:21px}
.foot .wm{font-size:1.5rem;margin-bottom:14px}.foot .wm svg{width:40px;height:28px}
.nav .logo{text-decoration:none;display:flex;align-items:center}
.foot .logo{text-decoration:none;display:inline-block}
.track figure{position:relative}
.ref{position:absolute;left:8px;top:8px;z-index:1;background:rgba(0,0,0,.6);color:#fff;font-size:.66rem;font-weight:600;letter-spacing:.04em;padding:3px 9px;border-radius:999px;pointer-events:none}
.hero .ref{left:auto;right:16px;top:auto;bottom:14px;z-index:2}
.navwrap{margin-top:0}.nav{position:relative;top:14px}
.d-card.soon{aspect-ratio:1/.8;cursor:pointer;text-decoration:none}
.d-card.soon svg{width:44%;height:auto;color:var(--gold);opacity:.75;margin-top:-34px;width:34%}
.cta{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}
.cta .mini{height:230px}
.inc{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:14px;text-align:center;font-size:.84rem;font-weight:600;line-height:1.3}
.inc img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:50%;border:2px solid var(--gold);margin-bottom:8px}
.revs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.rev{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}
.rev .st{color:var(--gold-deep);letter-spacing:.15em}
.rev p{margin:8px 0 12px;font-size:.94rem}
.rev b{font-family:var(--head);font-size:.9rem}
.rev small{display:block;color:var(--muted);font-size:.76rem}
.tbc{color:var(--gold);font-style:italic}
@media (max-width:1100px){.cta{grid-template-columns:1fr}.inc{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:640px){.revs{grid-template-columns:1fr}.chip b{font-size:.95rem}.chips{flex-wrap:wrap}}
"""


def e(s):
    return html.escape(s, quote=True)


def build(key, b):
    c = b["c"]
    css = CSS
    for old, new in [
        ("#001E19", c["ink"]), ("#07382F", c["ink2"]), ("#E4C45D", c["gold"]), ("#F3D982", c["goldhi"]), ("#9A7416", c["golddeep"]),
        ("#B9CBC3", c["salvia"]), ("#FBF6EE", c["bg"]), ("#FFFCF6", c["card"]), ("#F3E9D6", c["sand"]), ("#E8DCC3", c["line"]),
        ("#51635C", c["muted"]), ("#33443E", c["text"]), ("#DDE5E0", c["lite"]), ("#E3EBE6", c["lite"]), ("#DCE6E1", c["lite"]),
        ("#F3EEDD", c["strip"]), ("#FBF0D4", c["chip"]), ("#FFFBF3", c["g1"]), ("#F8EEDC", c["g2"]),
        ("rgba(0,30,25,", "rgba(%s," % rgb(c["ink"])), ("rgba(228,196,93,", "rgba(%s," % rgb(c["gold"])), ("rgba(0,20,16,", "rgba(%s," % c["lb"]),
        ('"Geist","Helvetica Neue",Arial,sans-serif', b["head"]), ('"Lora",Georgia,"Times New Roman",serif', b["serif"]),
        ('"Open Sans",system-ui,-apple-system,"Segoe UI",sans-serif', b["body"]),
        ("object-position:100% 40%", "object-position:" + b["hero_pos"]), ("object-position:78% 40%", "object-position:" + b["hero_pos"]),
    ]:
        assert old in css, old
        css = css.replace(old, new)
    css += EXTRA_CSS
    real = b.get("real", False)
    prod = PROD and (real or b.get("live"))
    live = prod and not real  # publicado con fotos de referencia y datos del sitio anterior
    if not real:
        css += ".diosas{grid-template-columns:minmax(0,1fr) minmax(0,1.35fr)}.d-gal{grid-template-columns:repeat(3,1fr)}@media (max-width:1100px){.diosas{grid-template-columns:1fr}}@media (max-width:640px){.d-gal{grid-template-columns:1fr 1fr}}\n"
    else:
        css += ".lang a{color:inherit;text-decoration:none}.lang a:hover{color:var(--gold)}@media (min-width:1101px){.d-gal{grid-auto-rows:1fr}.d-gal .d-card{aspect-ratio:auto;height:100%;min-height:172px}.d-gal button.d-card img{position:absolute;inset:0}}.d-card.soon.brand{aspect-ratio:1/.82;cursor:pointer;text-decoration:none}.d-card.soon.brand img{width:34%;height:auto;object-fit:contain;margin-top:-30px}.vid .who img{width:auto;height:34px;border-radius:8px;padding:3px}\n"
    if key == "imperio":
        # Línea gráfica del sitio actual: degradado azul noche, dorado, Rubik y botones con texto púrpura
        css += ".lg{display:inline-flex;align-items:center;gap:10px}.nav .logo .sym{height:44px;width:auto}.nav .logo .wd{height:18px;width:auto}.foot .logo img{width:auto}.foot .lg{flex-direction:column;gap:8px;margin-bottom:16px}.foot .logo .sym{height:84px;margin:0}.foot .logo .wd{height:26px;margin:0}.laurel{display:none}h1,h2,h3,h4{letter-spacing:-.01em}.hero h1{font-weight:500}.head-c h2{font-weight:500}.hero,.end{background:linear-gradient(135deg,#1F2D3D 0%,#0F1720 100%)}.btn.dark{background:#fff;color:#633991;border-color:#E2D9E5}.btn.dark:hover{background:#F3ECF5}.tagline{color:#C9A55C}\n"
    else:
        css += ".nav .logo img{height:50px}.foot .logo img{height:84px}.laurel{display:none}.head-c h2{font-weight:700}\n"

    msg = "Hola, vengo de su sitio web, deseo agendar un masaje"
    place = (b["addr"] + ", " if b["addr"] else "") + b["zone"]
    q = quote(b.get("map_q") or place)
    maps = "https://www.google.com/maps/search/?api=1&amp;query=" + q
    embed = "https://www.google.com/maps?q=%s&amp;z=%d&amp;output=embed" % (q, 15 if b["addr"] else 12)
    url = "https://%s/" % b["domain"]

    ld = {"@context": "https://schema.org", "@graph": [{
        "@type": "DaySpa", "@id": url + "#negocio", "name": b["full"], "alternateName": [b["name"]],
        "description": b["desc"], "url": url, "telephone": "+" + b["phone"],
        "priceRange": "$%s - $%s COP" % ("{:,}".format(min(p for _, p in b["offers"])).replace(",", "."), "{:,}".format(max(p for _, p in b["offers"])).replace(",", ".")),
        "address": {"@type": "PostalAddress", **({"streetAddress": b["addr"]} if b["addr"] else {}), "addressLocality": "Medellín", "addressRegion": "Antioquia", "addressCountry": "CO"},
        **({"geo": {"@type": "GeoCoordinates", "latitude": b["geo"][0], "longitude": b["geo"][1]}} if b.get("geo") else {}),
        "areaServed": [{"@type": "City", "name": "Medellín"}],
        **({"openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": b["hours"][0], "closes": b["hours"][1]}]} if b["hours"] else {}),
        **({"paymentAccepted": b["pay_ld"], "currenciesAccepted": "COP, USD"} if b.get("pay_ld") else {}),
        "contactPoint": {"@type": "ContactPoint", "contactType": "reservations", "telephone": "+" + b["phone"], "url": "https://wa.me/" + b["phone"], "availableLanguage": ["es"]},
        "sameAs": [b["ig"], b["tt"]],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Masajes y valores", "itemListElement": [
            {"@type": "Offer", "price": str(p), "priceCurrency": "COP", "itemOffered": {"@type": "Service", "name": n}} for n, p in b["offers"]]},
    }, {"@type": "WebSite", "@id": url + "#sitio", "url": url, "name": b["full"], "inLanguage": "es-CO", "publisher": {"@id": url + "#negocio"}}]}

    wa = lambda label, cls="btn", m=msg: '<a class="%s" data-wa="%s">%s</a>' % (cls, e(m), label)
    logo = b["logo_html"]
    if live:
        b = dict(b, icon="favicon.ico", hours_h="Escríbenos y te confirmamos el horario de hoy", pay="Consulta los medios de pago por WhatsApp",
                 gal_note="Imágenes de referencia.",
                 svc_note="Sesiones de 60 minutos; Trono Sagrado dura 90 minutos.")
        logo = logo.replace("https://www.imperiospa.com.co/images/favicon.ico", "favicon.ico")
    team_id = "especialistas"

    gal = "\n".join('      <figure>%s<img src="%s" alt="%s" loading="lazy"></figure>' % ("" if real else '<span class="ref">Imagen de referencia</span>', e(s), e(a)) for s, a in b["gallery"])
    cards = ""
    for i, (ico, h3, p, chips) in enumerate(b["cards"], 1):
        names = " o ".join(n for n, _ in chips)
        cards += ('    <article class="exp"><span class="num">%02d</span><svg class="ico"><use href="#%s"/></svg>\n'
                  '      <div><h3>%s</h3><p>%s</p></div>\n'
                  '      <div class="side"><div class="chips">%s</div>\n'
                  '        <a class="btn dark" data-wa="%s"><svg><use href="#i-cal"/></svg>Consultar disponibilidad →</a></div></article>\n') % (
            i, ico, e(h3), e(p), "".join('<span class="chip"><i>%s</i><b>%s</b></span>' % (e(n), v) for n, v in chips),
            e("%s: %s (%s)" % (msg, h3, names)))
    ph = "".join('<a class="d-card soon" data-wa="%s"><svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><circle cx="20" cy="14" r="6.5"/><path d="M7 36c0-8 6-13 13-13s13 5 13 13"/></svg><span><b>Terapeuta %d</b>Foto y nombre por confirmar</span></a>' % (e(msg), n) for n in range(1, 7))

    inc = ""
    if b["includes"]:
        inc = ('<section class="sec wrap" id="incluye">\n  <div class="head-c"><span class="eyebrow both">En cada sesión</span><h2>¿Qué incluyen nuestros masajes?</h2></div>\n  <div class="inc">%s</div>\n</section>\n'
               % "".join('<div><img src="%s" alt="" loading="lazy">%s</div>' % (T + f, e(n)) for f, n in b["includes"]))
    if real:
        ph = ""
    if live:
        ph = "".join('<figure class="d-card ref-card"><span class="ref">Imagen de referencia</span><img src="%s" alt="%s" loading="lazy"></figure>' % (e(s_.replace("w=700", "w=500")), e(a)) for s_, a in b["gallery"][:3])
        css += ".d-card.ref-card{position:relative;margin:0;aspect-ratio:1/1.25;overflow:hidden;border-radius:18px}.d-card.ref-card img{width:100%;height:100%;object-fit:cover;display:block}.d-card.ref-card{cursor:default}.d-card.ref-card .ref{inset:8px auto auto 8px;padding:3px 9px;background:rgba(0,0,0,.6);color:#fff;font-size:.66rem}.tbc{color:inherit;font-style:normal}\n"
    revs = ""
    if b["reviews"]:
        revs = ('<section class="sec wrap" id="resenas">\n  <div class="head-c"><span class="eyebrow both">Reseñas de Google</span><h2>%s</h2><p>Calificación “Excelente” en Google, con base en 23 reseñas.</p></div>\n  <div class="revs">%s</div>\n</section>\n'
                % (e(b.get("rev_title", "Lo que dicen quienes nos visitan")), "".join('<div class="rev"><div class="st" aria-label="5 de 5">★★★★★</div><p>%s</p><b>%s</b><small>Reseña en Google</small></div>' % (e(t), e(n)) for n, t in b["reviews"])))

    nav_items = [("#espacios", "Espacios"), ("#" + team_id, "Terapeutas"), ("#masajes", "Masajes")] + ([("#resenas", "Reseñas")] if b["reviews"] else [])
    addr_li = ("<li>%s, %s</li><li>%s</li>" % (e(b["addr"]), e(b.get("barrio", "Laureles")), e(b["near"]))) if b["addr"] else ('<li>%s</li>' if real else '<li class="tbc">%s</li>') % e(b["near"])
    hours_li = ("<li>%s</li>" % e(b["hours_h"])) if b["hours"] else '<li class="tbc">%s</li>' % e(b["hours_h"])
    if b.get("sunday"):
        hours_li += "<li>%s</li>" % e(b["sunday"])
    pay_li = "".join("<li>%s</li>" % e(x) for x in b["pay"]) if isinstance(b["pay"], list) else '<li class="tbc">%s</li>' % e(b["pay"])
    draft = "" if prod else ('<div class="draft"><b>Vista previa del nuevo sitio de %s</b> · Todavía no es el sitio en vivo</div>' % e(b["name"]) if real else
        '<div class="draft"><b>Demo de rediseño para %s</b> · Propuesta para aprobación, no es el sitio en vivo · Las fotos son de referencia y los datos salen del sitio actual</div>' % e(b["name"]))
    vid = ('<div class="vid" id="vid"><div class="who"><img src="%s" alt="">%s</div><video id="video" playsinline preload="none" poster="img/video-poster.webp" src="img/video.mp4"></video><button type="button" class="play" id="play" aria-label="Reproducir video">▶</button></div>' % (b["icon"], e(b["name"]))) if real else ""
    team_note = "" if real or live else '<p class="note">Aquí van las fotos y los nombres reales de las terapeutas cuando el spa los entregue.</p>'
    en = b.get("en", False)
    lang_nav = '<span class="lang"><b>ES</b> · <a href="en/">EN</a></span>\n    ' if en else ""
    lang_mob = '<a href="en/" lang="en">English</a>' if en else ""
    hreflang = ('<link rel="alternate" hreflang="es" href="%s">\n<link rel="alternate" hreflang="en" href="%sen/">\n<link rel="alternate" hreflang="x-default" href="%s">\n' % (url, url, url)) if en else ""
    hero_ref = "" if real else '<span class="ref">Imagen de referencia</span>'
    robots = "index, follow, max-image-preview:large" if prod else "noindex, nofollow"
    og_img = ('<meta property="og:image" content="%simg/og.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:image" content="%simg/og.jpg">\n' % (url, url)) if real else ""
    kw = ('<meta name="keywords" content="%s">\n' % e(b["keywords"])) if b.get("keywords") else ""
    last_tab = '<a href="#%s">Terapeutas</a>' % team_id if real else '<a href="#masajes">Masajes</a>'
    addr_label = e(place) if b["addr"] else ("Thao Spa · Ver en Google Maps" if real else "Medellín · dirección por confirmar")
    if real:
        ph = "".join('<button type="button" class="d-card" data-n="%s" aria-label="Ampliar foto de %s"><img src="img/%s.webp" alt="%s de %s" style="object-position:%s" loading="lazy"><span><b>%s</b>Ampliar foto ›</span></button>' % (n, n, f, n, e(b["name"]), pos, n) for n, f, pos in b["team"])
        if len(b["team"]) % 2:
            ph += '<a class="d-card soon brand" data-wa="%s"><img src="%s" alt=""><span><b>%s</b>Consulta disponibilidad ›</span></a>' % (e(msg), "simbolo-imperio.png" if key == "imperio" else b["icon"], e(b["name"]))

    body = f"""
{SYMBOLS}

{draft}

<div class="navwrap" id="top"><div class="wrap">
  <header class="nav">
    <a class="logo" href="#top" aria-label="{e(b['name'])}, inicio">{logo}</a>
    <ul>
      {''.join('<li><a href="%s">%s</a></li>' % x for x in nav_items)}
    </ul>
    {lang_nav}{wa('Agenda tu masaje ↗')}
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mobileMenu" aria-label="Abrir menú"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 8h16M4 16h16"/></svg></button>
  </header>
</div></div>
<nav class="mobile-menu" id="mobileMenu" aria-label="Menú principal">
  {''.join('<a href="%s">%s</a>' % x for x in nav_items)}{lang_mob}
  {wa('Agenda tu masaje ↗')}
</nav>

<main>
<section class="hero">
  <img class="bg" src="{e(b['hero_img'])}" alt="">
  {hero_ref}
  <div class="wrap">
    <h1>{b['h1']}</h1>
    <p class="tagline">{e(b['tagline'])}</p>
    <p class="sub">{e(b['sub'])}</p>
    <div class="acts">
      {wa('Agenda tu masaje ↗')}
      <a class="btn ghost" href="#masajes">Masajes y valores ↗</a>
      <a class="btn ghost" href="#{team_id}">Ver terapeutas ↗</a>
    </div>
  </div>
</section>

<section class="sec wrap" id="espacios">
  <div class="head-c"><span class="eyebrow both">Espacios del spa</span><h2>{e(b['gal_title'])}</h2></div>
  <div class="car-wrap"><div class="car">
    <button type="button" class="arrow pv" id="espPv" aria-label="Fotos anteriores">‹</button>
    <div class="track" id="espTrack" tabindex="0" aria-label="Galería de espacios, desliza para ver más">
{gal}
    </div>
    <button type="button" class="arrow nx" id="espNx" aria-label="Más fotos">›</button>
  </div></div>
  <p class="note">{e(b['gal_note'])} Toca una foto para ampliarla.</p>
</section>

{inc}
<section class="sec wrap" id="{team_id}">
  <div class="diosas">
    <div class="d-txt">
      <span class="eyebrow">{e(b['team_eyebrow'])}</span>
      <h2>{e(b['team_h2'])}</h2>
      {''.join('<p>%s</p>' % e(p) for p in b['team_p'])}
      <div class="icons">
        {''.join('<div><svg><use href="#%s"/></svg>%s</div>' % (i, e(t)) for i, t in b['icons'])}
      </div>
      {wa('Escríbenos por WhatsApp →', 'btn dark')}
    </div>
    <div class="d-gal"{' id="team"' if real else ''}>{ph}</div>
    {vid}
  </div>
  {team_note}
</section>

<section class="sec wrap" id="masajes">
  <div class="head-c exp-head">
    <span class="eyebrow both">Masajes relajantes Medellín</span><br>
    <h2><svg class="laurel"><use href="#i-laurel"/></svg>Elige tu experiencia<svg class="laurel r"><use href="#i-laurel"/></svg></h2>
    <p>{e(b['svc_note'])}</p>
    <div class="pill-line"><span><svg><use href="#i-lotus"/></svg>{e(b['pill'])}</span></div>
  </div>
  <div class="exps">
{cards}  </div>
</section>

{revs}
<div class="strip" id="reservar">
  <h2>Empieza hoy tu momento de bienestar</h2>
  <p>Estamos en {e(b['zone'])}. Escríbenos por WhatsApp y te atendemos de inmediato.</p>
</div>
</main>

<div class="end"><div class="end-in">
  <div class="cta">
    <div><h2>¿Listo para sentirte mejor?</h2><p>Habla directamente con un asesor de {e(b['name'])} y elige el masaje que más te guste. Sin llenar formularios ni esperar.</p>
      {wa('Agenda tu masaje ↗')}</div>
    <div class="mini">
      <iframe title="Mapa de ubicación de {e(b['name'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{embed}"></iframe>
      <a href="{maps}" target="_blank" rel="noopener"><svg><use href="#i-pin"/></svg>{addr_label}<span>↗</span></a>
    </div>
  </div>
  <footer class="foot">
    <div><a class="logo" href="#top">{logo}</a><p>{e(b['foot_p'])}</p></div>
    <div><h4>Enlaces</h4><ul>{''.join('<li><a href="%s">%s</a></li>' % x for x in nav_items)}</ul></div>
    <div><h4>Masajes</h4><ul>{''.join('<li><a href="#masajes">%s</a></li>' % e(s) for s in b['foot_svc'])}</ul></div>
    <div><h4>Horarios y pagos</h4><ul>{hours_li}{pay_li}</ul></div>
    <div><h4>Contacto</h4><ul>{addr_li}<li><a href="https://wa.me/{b['phone']}" target="_blank" rel="noopener">{b['phone_h']}</a></li><li><a href="{b['ig']}" target="_blank" rel="noopener">Instagram</a> · <a href="{b['tt']}" target="_blank" rel="noopener">TikTok</a></li></ul></div>
  </footer>
  <div class="foot-base"><span>© 2026 {e(b['full'])}</span><span>Privacidad · Términos</span></div>
</div></div>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Foto ampliada"><img id="lbImg" alt=""><button type="button" class="x" id="lbX" aria-label="Cerrar">✕</button><button type="button" class="pv" id="lbPv" aria-label="Foto anterior">←</button><button type="button" class="nx" id="lbNx" aria-label="Foto siguiente">→</button><div class="cap"><span id="lbCap"></span><a class="btn" id="lbBook" target="_blank" rel="noopener" hidden>Reservar ↗</a></div></div>

<div class="bot" id="bot" role="dialog" aria-label="Asistente virtual de {e(b['name'])}">
  <header><div>Asistente virtual<small>Respuestas al instante</small></div><button type="button" id="botX" aria-label="Cerrar asistente">✕</button></header>
  <div class="log" id="botLog" aria-live="polite"></div>
  <div class="opts" id="botOpts"></div>
  <form id="botForm"><input id="botIn" autocomplete="off" placeholder="Escribe tu mensaje…" aria-label="Escribe tu mensaje"><button type="submit" aria-label="Enviar">➤</button></form>
</div>
<button type="button" class="bot-btn" id="botBtn" aria-expanded="false" aria-controls="bot" aria-label="Abrir asistente virtual"><svg><use href="#i-chat"/></svg></button>
<a class="wa" data-wa="{e(msg)}" aria-label="Escribir por WhatsApp"><svg aria-hidden="true"><use href="#i-wa"/></svg><span>WhatsApp</span></a>

<nav class="mbar" aria-label="Acciones rápidas">
  <a data-wa="{e(msg)}">WhatsApp</a>
  <a href="{maps}" target="_blank" rel="noopener">Cómo llegar</a>
  {last_tab}
</nav>
"""

    # Script: se reutiliza el de Olimpo con los datos de cada marca
    js = JS
    def sub(old, new, count=1):
        nonlocal js
        assert old in js, old[:60]
        js = js.replace(old, new) if count == 0 else js.replace(old, new, count)
    sub("https://wa.me/573043635398?text=", "https://wa.me/%s?text=" % b["phone"])
    sub(",skokka:'D1',mileroticos:'D2',photoprepagos:'D3'", "")
    sub("'olRef'", "'%sRef'" % key, 0)
    sub("Carrera 77B #48B-41, Laureles, Medellín", place, 0)
    # Terapeutas, video y fachada no existen en los demos
    js = re.sub(r"  // Terapeutas\..*?\n\n", "", js, flags=re.S)
    js = re.sub(r"  \$\('ctaPic'\).*?\n", "", js)
    if not real:
        js = re.sub(r"  // Video\n.*?\n\n", "", js, flags=re.S)
        js = re.sub(r"  var cards=.*?\n  cards\.forEach.*?\n", "", js, flags=re.S)
    horario = ("Nuestro horario es de %s%s." % (b["hours_h"].lower(), (", y " + b["sunday"].lower()) if b.get("sunday") else "")) if b["hours"] else "Escríbenos y te confirmamos el horario de hoy."
    sub("Hola, soy la asistente virtual de Olimpo. Nuestro horario es de 11 am a 7 pm de lunes a sábado, y domingos bajo reserva.", "Hola, soy la asistente virtual de %s. %s" % (b["name"], horario))
    lst = lambda items: "li([" + ",".join("['%s','%s']" % (n, "$" + "{:,}".format(p).replace(",", ".")) for n, p in items) + "])"
    pare = [o for o in b["offers"] if "areja" in o[0]]
    js = re.sub(r"  var pareja=.*?\n", "  var pareja=%s;\n" % lst(pare)[3:-1], js)
    js = re.sub(r"li\(\[\['Olimpo'.*?\]\]\)", lambda m: lst(b["offers"]), js)
    ubic = ("Atendemos de %s%s. Estamos en la %s." % (b["hours_h"].lower(), (", y " + b["sunday"].lower()) if b.get("sunday") else "", place)) if b["hours"] and b["addr"] else \
           ("Estamos en %s. Escríbenos y te confirmamos el horario de hoy." % place) if b["addr"] else \
           ("Atendemos de %s%s. Estamos en Medellín, %s. Escríbenos y te enviamos la ubicación exacta." % (b["hours_h"].lower(), (", y " + b["sunday"].lower()) if b.get("sunday") else "", b["near"].lower()))
    sub("Atendemos de lunes a sábado de 11 am a 7 pm, y domingos bajo reserva. Estamos en la %s." % place, ubic)
    if b.get("map_q"):
        js = js.replace("encodeURIComponent('%s')" % place, "encodeURIComponent('%s')" % b["map_q"])
    if not b["addr"]:
        js = re.sub(r"<iframe title=\"Mapa\".*?</iframe><a class=\"btn\" target=\"_blank\" rel=\"noopener\" href=\"'\+MAPS\+'\">Cómo llegar ↗</a>", "'+waBtn+'", js)
    med = ""
    seo = pathlib.Path("/mnt/project-files/%s-seo/medicion.html" % key)
    if prod and seo.exists():
        # La medición (GTM + whatsapp_click) la mantiene el hilo de SEO; se quita el gtag propio para no duplicar
        js = re.sub(r"  // Si GA4 está instalado.*?\n.*?\n.*?\n", "", js)
        assert "gtag" not in js
        med = seo.read_text(encoding="utf-8")
    assert "Olimpo" not in js and "olimpo" not in js, re.findall(r".{30}[Oo]limpo.{30}", js)

    out = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="{robots}">
<title>{e(b['title'])}</title>
<meta name="description" content="{e(b['desc'])}">
{kw}{hreflang}<link rel="canonical" href="{url}">
<meta name="geo.region" content="CO-ANT">
<meta name="geo.placename" content="{e(b['zone'])}">
<meta name="theme-color" content="{c['ink']}">
<link rel="icon" href="{b['icon']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CO">
<meta property="og:site_name" content="{e(b['full'])}">
<meta property="og:title" content="{e(b['title'])}">
<meta property="og:description" content="{e(b['desc'])}">
<meta property="og:url" content="{url}">
{og_img}<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={b['fonts']}&display=swap">
<style>{css}</style>
</head>
<body>
{body}
<script>
{js}</script>
{med}</body>
</html>
"""
    low = out.lower()
    for w in ("olimpo", "placer", "sensorial", "griega", "erótic", "erotic", "voyer", "desnud"):
        assert w not in low, (key, w, re.findall(r".{40}%s.{20}" % w, low)[:2])
    d = (ROOT / "produccion" / key) if prod else (ROOT / key)
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out, encoding="utf-8")
    if en:
        sys.path.insert(0, str(pathlib.Path(__file__).parent))
        mod = __import__("en_%s" % key)
        (d / "en").mkdir(exist_ok=True)
        (d / "en" / "index.html").write_text(mod.traducir(out), encoding="utf-8")
    print(key, len(out))


import sys, shutil
PROD = False
for k, v in BRANDS.items():
    build(k, v)
if "--prod" in sys.argv:
    PROD = True
    for k, v in BRANDS.items():
        if v.get("real") or v.get("live"):
            build(k, v)
            dst = ROOT / "produccion" / k
            if (ROOT / k / "img").exists():
                shutil.copytree(ROOT / k / "img", dst / "img", dirs_exist_ok=True)
            for f in (ROOT / k).iterdir():
                if f.is_file() and f.name != "index.html":
                    shutil.copy(f, dst / f.name)
