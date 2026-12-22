#!/usr/bin/env python3
"""Generate JSON content files and SVG card visuals."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from cards_data import CARDS
from svg_motifs import MOTIFS, render

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "assets", "data")
IMG = os.path.join(ROOT, "assets", "img", "cards")

FORBIDDEN = ("--", "—", "–")


def check_copy():
    bad = []
    ids = []
    for c in CARDS:
        ids.append(c["id"])
        for field in ("title", "blurb", "description", "usage", "risks"):
            for lang, text in c[field].items():
                for token in FORBIDDEN:
                    if token in text:
                        bad.append(f"{c['id']}.{field}.{lang}: {token}")
        if c.get("author"):
            for token in FORBIDDEN:
                if token in c["author"]:
                    bad.append(f"{c['id']}.author: {token}")
    if len(CARDS) != 59:
        bad.append(f"expected 59 cards, got {len(CARDS)}")
    if len(set(ids)) != len(ids):
        bad.append("duplicate ids")
    missing_svg = [i for i in ids if i not in MOTIFS]
    if missing_svg:
        bad.append("missing motifs: " + ", ".join(missing_svg))
    extra_svg = [i for i in MOTIFS if i not in ids]
    if extra_svg:
        bad.append("extra motifs: " + ", ".join(extra_svg))
    if bad:
        raise SystemExit("Copy/SVG check failed:\n" + "\n".join(bad))


def card_payload(c):
    out = {
        "id": c["id"],
        "image": f"assets/img/cards/{c['id']}.svg",
        "evidence": c["evidence"],
        "title": c["title"],
        "blurb": c["blurb"],
        "description": c["description"],
        "usage": c["usage"],
        "risks": c["risks"],
    }
    if c.get("author"):
        out["author"] = c["author"]
    if c.get("amazon"):
        q = c["amazon"].replace(" ", "+")
        out["amazon"] = f"https://www.amazon.com/s?k={q}"
    return out


def dump(name, obj):
    path = os.path.join(DATA, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def groups(section, mapping):
    items = [c for c in CARDS if c["section"] == section]
    sections = []
    for gid, meta in mapping:
        sections.append({
            "id": gid,
            "title": meta["title"],
            "intro": meta["intro"],
            "items": [card_payload(c) for c in items if c["group"] == gid],
        })
    return sections


def main():
    check_copy()
    os.makedirs(IMG, exist_ok=True)
    for c in CARDS:
        with open(os.path.join(IMG, c["id"] + ".svg"), "w", encoding="utf-8") as f:
            f.write(render(c["id"]))

    dump("food.json", {
        "disclaimer": {
            "it": "I contenuti di questa sezione hanno finalita informative e di benessere. Non costituiscono consigli medici, diagnosi o cure. Per qualsiasi condizione di salute, prima di modificare dieta o integratori, consulta un professionista sanitario qualificato.",
            "en": "The content in this section is for information and wellness only. It is not medical advice, diagnosis, or treatment. For any health condition, consult a qualified healthcare professional before changing diet or supplements.",
            "es": "El contenido de esta seccion es solo informativo y de bienestar. No constituye consejo medico, diagnostico ni tratamiento. Ante cualquier condicion de salud, consulta a un profesional sanitario cualificado antes de cambiar la dieta o los suplementos.",
        },
        "sections": groups("health", [
            ("foods", {
                "title": {"it": "Cibi da supermercato", "en": "Supermarket foods", "es": "Alimentos de supermercado"},
                "intro": {
                    "it": "Dodici alimenti accessibili, con dosi pratiche e cautele reali. Ogni scheda indica cosa succede se si usa male o si ignora il punto.",
                    "en": "Twelve accessible foods, with practical doses and real cautions. Each card states what happens if the point is misused or ignored.",
                    "es": "Doce alimentos accesibles, con dosis practicas y precauciones reales. Cada ficha indica que ocurre si se usa mal o se ignora el punto.",
                },
            }),
            ("protocols", {
                "title": {"it": "Protocolli fisiologici", "en": "Physiological protocols", "es": "Protocolos fisiologicos"},
                "intro": {
                    "it": "Cinque pratiche brevi su luce, respiro, movimento, voce e orari dei pasti, con indicazioni concrete.",
                    "en": "Five short practices on light, breath, movement, voice and meal timing, with concrete instructions.",
                    "es": "Cinco practicas breves sobre luz, respiracion, movimiento, voz y horarios de comida, con indicaciones concretas.",
                },
            }),
            ("reduce", {
                "title": {"it": "Da ridurre con criterio", "en": "Reduce with care", "es": "Reducir con criterio"},
                "intro": {
                    "it": "Cinque voci concrete da limitare, con il costo pratico se restano invariate.",
                    "en": "Five concrete items to limit, with the practical cost if they stay unchanged.",
                    "es": "Cinco puntos concretos a limitar, con el coste practico si se dejan igual.",
                },
            }),
        ]),
    })

    dump("frequencies.json", {
        "sections": groups("frequencies", [
            ("science", {
                "title": {"it": "Scienza acustica", "en": "Acoustic science", "es": "Ciencia acustica"},
                "intro": {
                    "it": "Sei schede su neuroscienze, mascheramento acustico, voce, cimatica e risonanza di Schumann, con il livello di evidenza dichiarato.",
                    "en": "Six cards on neuroscience, acoustic masking, voice, cymatics and Schumann resonance, with the evidence level stated.",
                    "es": "Seis fichas sobre neurociencia, enmascaramiento acustico, voz, cimatica y resonancia de Schumann, con el nivel de evidencia declarado.",
                },
            }),
            ("tradition", {
                "title": {"it": "Tradizioni sonore", "en": "Sound traditions", "es": "Tradiciones sonoras"},
                "intro": {
                    "it": "Quattro pratiche simboliche presentate con trasparenza: utili come ascolto contemplativo, senza promesse cliniche.",
                    "en": "Four symbolic practices presented transparently: useful as contemplative listening, without clinical promises.",
                    "es": "Cuatro practicas simbolicas presentadas con transparencia: utiles como escucha contemplativa, sin promesas clinicas.",
                },
            }),
        ]),
    })

    dump("sleep.json", {
        "intro": {
            "it": "Cinque protocolli avanzati per il sonno profondo: temperatura, amarena, magnesio e glicina, luce serale e risvegli notturni.",
            "en": "Five advanced protocols for deep sleep: temperature, tart cherry, magnesium and glycine, evening light, and night wakings.",
            "es": "Cinco protocolos avanzados para el sueno profundo: temperatura, cereza acida, magnesio y glicina, luz nocturna y despertares.",
        },
        "topics": [card_payload(c) for c in CARDS if c["section"] == "sleep-focus" and c["group"] == "sleep"],
    })
    dump("focus.json", {
        "intro": {
            "it": "Cinque protocolli per il focus profondo: cicli da 90 minuti, residuo attentivo, L-teanina, visione panoramica e audio senza parole.",
            "en": "Five protocols for deep focus: 90-minute cycles, attention residue, L-theanine, panoramic vision, and lyric-free audio.",
            "es": "Cinco protocolos para el enfoque profundo: ciclos de 90 minutos, residuo atencional, L-teanina, vision panoramica y audio sin letra.",
        },
        "topics": [card_payload(c) for c in CARDS if c["section"] == "sleep-focus" and c["group"] == "focus"],
    })
    dump("hidden.json", {
        "intro": {
            "it": "Otto temi storici e scientifici documentati: materiali antichi, acustica e scienza medica dimenticata, senza speculazioni.",
            "en": "Eight documented historical and scientific themes: ancient materials, acoustics and forgotten medical science, without speculation.",
            "es": "Ocho temas historicos y cientificos documentados: materiales antiguos, acustica y ciencia medica olvidada, sin especulacion.",
        },
        "topics": [card_payload(c) for c in CARDS if c["section"] == "hidden"],
    })

    book_groups = [
        ("sleep", {"it": "Sonno e ritmi circadiani", "en": "Sleep and circadian rhythms", "es": "Sueno y ritmos circadianos"}),
        ("breath", {"it": "Respiro e fisiologia", "en": "Breath and physiology", "es": "Respiracion y fisiologia"}),
        ("nutrition", {"it": "Nutrizione e microbioma", "en": "Nutrition and microbiome", "es": "Nutricion y microbioma"}),
        ("sound", {"it": "Suono e neuroscienze", "en": "Sound and neuroscience", "es": "Sonido y neurociencia"}),
        ("focus", {"it": "Focus profondo", "en": "Deep focus", "es": "Enfoque profundo"}),
        ("ancient", {"it": "Conoscenza antica", "en": "Ancient knowledge", "es": "Conocimiento antiguo"}),
    ]
    dump("books.json", {
        "sections": [
            {
                "id": gid,
                "title": title,
                "intro": {
                    "it": "Titoli verificati, con autore e anno. Il link Amazon e una ricerca pronta da sostituire con un affiliato.",
                    "en": "Verified titles, with author and year. The Amazon link is a search ready to swap for an affiliate URL.",
                    "es": "Titulos verificados, con autor y ano. El enlace de Amazon es una busqueda lista para sustituir por un afiliado.",
                },
                "books": [card_payload(c) for c in CARDS if c["section"] == "books" and c["group"] == gid],
            }
            for gid, title in book_groups
        ]
    })
    print(f"Wrote {len(CARDS)} cards and SVG visuals")


if __name__ == "__main__":
    main()
