#!/usr/bin/env python3
"""Generate JSON content files. Card images are local photographs."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from cards_data import CARDS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "assets", "data")
IMG = os.path.join(ROOT, "assets", "images", "cards")

FORBIDDEN = ("--", "—", "–")


def check_copy():
    bad = []
    ids = []
    for c in CARDS:
        ids.append(c["id"])
        fields = ["title", "blurb", "description"]
        if c.get("section") != "hidden":
            fields.extend(["usage", "risks"])
        for field in fields:
            for lang, text in c[field].items():
                for token in FORBIDDEN:
                    if token in text:
                        bad.append(f"{c['id']}.{field}.{lang}: {token}")
        if c.get("author"):
            for token in FORBIDDEN:
                if token in c["author"]:
                    bad.append(f"{c['id']}.author: {token}")
    if len(CARDS) != 65:
        bad.append(f"expected 65 cards, got {len(CARDS)}")
    if len(set(ids)) != len(ids):
        bad.append("duplicate ids")
    missing_photo = [i for i in ids if not os.path.isfile(os.path.join(IMG, i + ".jpg"))]
    if missing_photo:
        bad.append("missing photos: " + ", ".join(missing_photo))
    if bad:
        raise SystemExit("Copy/photo check failed:\n" + "\n".join(bad))


def card_payload(c):
    out = {
        "id": c["id"],
        "image": f"assets/images/cards/{c['id']}.jpg",
        "evidence": c["evidence"],
        "title": c["title"],
        "blurb": c["blurb"],
        "description": c["description"],
    }
    if c.get("section") != "hidden":
        out["usage"] = c["usage"]
        out["risks"] = c["risks"]
    if c.get("author"):
        out["author"] = c["author"]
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
            ("solfeggio", {
                "title": {"it": "Frequenze Solfeggio e Hz", "en": "Solfeggio and Hz frequencies", "es": "Frecuencias Solfeggio y Hz"},
                "intro": {
                    "it": "Dieci frequenze classiche, da 174 a 963 Hz, con associazioni tradizionali, uso di ascolto e cautele. Sono pratiche di meditazione sonora, senza promesse mediche.",
                    "en": "Ten classic frequencies, from 174 to 963 Hz, with traditional associations, listening use and cautions. They are sound meditation practices, without medical promises.",
                    "es": "Diez frecuencias clasicas, de 174 a 963 Hz, con asociaciones tradicionales, uso de escucha y precauciones. Son practicas de meditacion sonora, sin promesas medicas.",
                },
            }),
            ("brainwaves", {
                "title": {"it": "Bande cerebrali e binaurali", "en": "Brainwave and binaural bands", "es": "Bandas cerebrales y binaurales"},
                "intro": {
                    "it": "Delta, Theta, Alpha, Beta e Gamma: cosa indica ogni banda, come ascoltare in sicurezza e quale livello di evidenza dichiarare.",
                    "en": "Delta, Theta, Alpha, Beta and Gamma: what each band refers to, how to listen safely, and which evidence level to state.",
                    "es": "Delta, Theta, Alfa, Beta y Gamma: que indica cada banda, como escuchar con seguridad y que nivel de evidencia declarar.",
                },
            }),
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

    guides_path = os.path.join(DATA, "books.json")
    with open(guides_path, encoding="utf-8") as f:
        guides = json.load(f)
    themes = guides.get("themes") or []
    if len(themes) != 6:
        raise SystemExit(f"expected 6 guide themes, got {len(themes)}")
    guide_bad = []
    def walk(obj, path):
        if isinstance(obj, dict):
            for k, v in obj.items():
                walk(v, f"{path}.{k}")
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                walk(v, f"{path}[{i}]")
        elif isinstance(obj, str):
            for token in FORBIDDEN:
                if token in obj:
                    guide_bad.append(f"{path}: {token}")
    walk(guides, "books")
    if guide_bad:
        raise SystemExit("Guide copy check failed:\n" + "\n".join(guide_bad))
    print(f"Wrote {len(CARDS)} cards")


if __name__ == "__main__":
    main()
