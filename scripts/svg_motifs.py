# Unique SVG motifs for each of the 59 AwakerHz cards.
# Palette: dark cosmic, gold, purple, cyan.

GOLD = "#F59E0B"
GOLD2 = "#FBBF24"
PURPLE = "#A855F7"
PURPLE_D = "#7C3AED"
CYAN = "#22D3EE"
CYAN_D = "#06B6D4"
CREAM = "#E2E8F0"
MUTED = "#94A3B8"


def frame(inner, uid):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#14082a"/>
      <stop offset="55%" stop-color="#0b1024"/>
      <stop offset="100%" stop-color="#07141c"/>
    </linearGradient>
    <linearGradient id="{uid}-g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{PURPLE}"/>
      <stop offset="100%" stop-color="{CYAN}"/>
    </linearGradient>
    <radialGradient id="{uid}-glow" cx="50%" cy="48%" r="55%">
      <stop offset="0%" stop-color="{PURPLE_D}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{PURPLE_D}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="320" height="180" rx="16" fill="url(#{uid}-bg)"/>
  <rect x="1.2" y="1.2" width="317.6" height="177.6" rx="15" fill="none" stroke="url(#{uid}-g)" stroke-opacity="0.45"/>
  <circle cx="160" cy="90" r="78" fill="url(#{uid}-glow)"/>
  <circle cx="28" cy="24" r="1.2" fill="{CREAM}" opacity="0.45"/>
  <circle cx="292" cy="30" r="1" fill="{CREAM}" opacity="0.35"/>
  <circle cx="48" cy="156" r="1" fill="{GOLD}" opacity="0.4"/>
  <circle cx="276" cy="150" r="1.3" fill="{CYAN}" opacity="0.4"/>
  <circle cx="160" cy="18" r="0.9" fill="{CREAM}" opacity="0.5"/>
  {inner}
</svg>
'''


MOTIFS = {}


def motif(cid):
    def deco(fn):
        MOTIFS[cid] = fn
        return fn
    return deco


@motif("h-garlic")
def _():
    return f'''
    <ellipse cx="160" cy="118" rx="46" ry="28" fill="#F8FAFC" opacity="0.92"/>
    <path d="M160 42c-8 18-22 34-22 52 0 16 10 26 22 26s22-10 22-26c0-18-14-34-22-52z" fill="#F1F5F9"/>
    <path d="M160 48c-4 14-14 28-14 42 0 10 6 16 14 16s14-6 14-16c0-14-10-28-14-42z" fill="#E2E8F0"/>
    <path d="M148 78c8 6 16 6 24 0" fill="none" stroke="{GOLD}" stroke-width="1.4"/>
    <path d="M118 96l18 10M202 96l-18 10" stroke="{GOLD2}" stroke-width="1.6" stroke-linecap="round"/>
    <circle cx="132" cy="92" r="3" fill="{GOLD}"/>
    <circle cx="188" cy="92" r="3" fill="{GOLD}"/>
    '''


@motif("h-broccoli")
def _():
    return f'''
    <rect x="152" y="108" width="16" height="36" rx="4" fill="#4ADE80"/>
    <circle cx="160" cy="78" r="28" fill="#22C55E"/>
    <circle cx="136" cy="88" r="18" fill="#16A34A"/>
    <circle cx="184" cy="88" r="18" fill="#16A34A"/>
    <circle cx="148" cy="64" r="14" fill="#4ADE80"/>
    <circle cx="174" cy="64" r="14" fill="#4ADE80"/>
    <circle cx="214" cy="118" r="7" fill="{GOLD}"/>
    <circle cx="226" cy="108" r="5" fill="{GOLD2}"/>
    <circle cx="206" cy="108" r="4.5" fill="{GOLD}"/>
    <path d="M214 126v16" stroke="{GOLD}" stroke-width="1.4"/>
    '''


@motif("h-evoo")
def _():
    return f'''
    <rect x="138" y="48" width="44" height="18" rx="4" fill="{GOLD}"/>
    <path d="M132 66h56l8 78c0 10-16 16-36 16s-36-6-36-16z" fill="#14532D" stroke="{GOLD2}" stroke-width="1.5"/>
    <ellipse cx="160" cy="108" rx="16" ry="22" fill="{GOLD}" opacity="0.85"/>
    <path d="M160 92c8 10 8 22 0 32-8-10-8-22 0-32z" fill="{GOLD2}"/>
    <circle cx="214" cy="70" r="10" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M214 64v12M208 70h12" stroke="{CYAN}" stroke-width="1.2"/>
    '''


@motif("h-turmeric")
def _():
    return f'''
    <ellipse cx="128" cy="108" rx="34" ry="18" fill="{GOLD}" transform="rotate(-18 128 108)"/>
    <ellipse cx="168" cy="96" rx="30" ry="16" fill="{GOLD2}" transform="rotate(12 168 96)"/>
    <ellipse cx="198" cy="118" rx="26" ry="14" fill="#D97706" transform="rotate(-8 198 118)"/>
    <circle cx="214" cy="62" r="8" fill="#1F2937"/>
    <circle cx="228" cy="72" r="6" fill="#111827"/>
    <circle cx="206" cy="74" r="5" fill="#374151"/>
    <path d="M96 132c20-8 48-8 70 0" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0.6"/>
    '''


@motif("h-starch")
def _():
    return f'''
    <ellipse cx="118" cy="108" rx="40" ry="26" fill="#F8FAFC"/>
    <ellipse cx="118" cy="104" rx="28" ry="16" fill="#E2E8F0"/>
    <path d="M196 78c18 0 34 16 34 34s-16 30-34 30-28-12-28-30 10-34 28-34z" fill="#FDE68A"/>
    <path d="M196 86c12 0 22 10 22 22" fill="none" stroke="#F59E0B" stroke-width="2"/>
    <rect x="86" y="48" width="148" height="18" rx="4" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M96 57h20M128 57h20M160 57h20M192 57h20" stroke="{CYAN}" stroke-width="1.4"/>
    <text x="160" y="44" text-anchor="middle" fill="{CYAN}" font-size="11" font-family="Raleway,sans-serif">12-24h</text>
    '''


@motif("h-sardines")
def _():
    return f'''
    <path d="M70 96c28-28 78-34 118-18 18 8 34 8 50 0-10 18-10 30 0 46-16-8-32-8-50 0-40 16-90 10-118-18z" fill="{CYAN_D}"/>
    <path d="M86 96c24-16 64-20 96-8" fill="none" stroke="{CYAN}" stroke-width="1.4" opacity="0.7"/>
    <circle cx="92" cy="92" r="3.2" fill="#0F172A"/>
    <path d="M188 78l28-16 8 18" fill="{PURPLE}"/>
    <path d="M78 118c40 10 92 8 130-8" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity="0.7"/>
    '''


@motif("h-eggs")
def _():
    return f'''
    <ellipse cx="132" cy="100" rx="34" ry="44" fill="#F8FAFC"/>
    <ellipse cx="188" cy="108" rx="30" ry="38" fill="#F1F5F9"/>
    <circle cx="132" cy="108" r="14" fill="{GOLD}"/>
    <circle cx="188" cy="114" r="12" fill="{GOLD2}"/>
    <path d="M118 78c8-10 20-12 28-4" fill="none" stroke="#CBD5E1" stroke-width="2"/>
    '''


@motif("h-fermented")
def _():
    return f'''
    <rect x="86" y="58" width="62" height="84" rx="10" fill="#E0F2FE" stroke="{CYAN}" stroke-width="1.5"/>
    <rect x="92" y="70" width="50" height="18" rx="3" fill="#BAE6FD"/>
    <circle cx="108" cy="108" r="4" fill="{PURPLE}"/>
    <circle cx="124" cy="118" r="3" fill="{CYAN_D}"/>
    <circle cx="116" cy="128" r="3.5" fill="{GOLD}"/>
    <path d="M176 70h70v72c0 8-16 14-35 14s-35-6-35-14z" fill="#DCFCE7" stroke="#4ADE80" stroke-width="1.5"/>
    <path d="M186 92h50M186 108h50M186 124h50" stroke="#86EFAC" stroke-width="2"/>
    '''


@motif("h-cacao")
def _():
    return f'''
    <ellipse cx="160" cy="96" rx="28" ry="40" fill="#7C2D12" transform="rotate(-18 160 96)"/>
    <path d="M148 70c10 8 18 22 16 40" fill="none" stroke="{GOLD}" stroke-width="1.5"/>
    <rect x="196" y="108" width="46" height="28" rx="4" fill="#3F1D0F" stroke="{GOLD}" stroke-width="1.2"/>
    <path d="M196 122h46M219 108v28" stroke="{GOLD}" stroke-width="1"/>
    <circle cx="108" cy="70" r="10" fill="#FDE68A" opacity="0.8"/>
    '''


@motif("h-pumpkin")
def _():
    return f'''
    <ellipse cx="160" cy="100" rx="52" ry="40" fill="#EA580C"/>
    <path d="M160 60c0 80 0 80 0 80" stroke="#C2410C" stroke-width="2"/>
    <path d="M128 68c10 64 10 64 10 64M192 68c-10 64-10 64-10 64" fill="none" stroke="#C2410C" stroke-width="1.6"/>
    <rect x="154" y="48" width="12" height="16" rx="3" fill="#4D7C0F"/>
    <ellipse cx="214" cy="128" rx="10" ry="16" fill="#FDE68A" transform="rotate(20 214 128)"/>
    <ellipse cx="232" cy="118" rx="8" ry="13" fill="#FCD34D" transform="rotate(-12 232 118)"/>
    '''


@motif("h-greentea")
def _():
    return f'''
    <path d="M108 78h78c0 36-16 58-39 58s-39-22-39-58z" fill="#14532D" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M186 90h16c8 0 12 8 12 16s-6 16-14 16h-10" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <path d="M128 62c8-16 20-16 28 0M148 58c8-14 18-14 24 0" fill="none" stroke="{GOLD}" stroke-width="1.5"/>
    <ellipse cx="214" cy="128" rx="22" ry="10" fill="#166534"/>
    <path d="M214 118c8-18 22-18 28 0" fill="#22C55E"/>
    '''


@motif("h-ginger-rosemary")
def _():
    return f'''
    <path d="M92 118c10-28 28-40 40-28 8 8 6 20-4 28 18 4 28-8 36-4 10 6 8 20-6 26-22 8-52 2-66-22z" fill="#FBBF24"/>
    <path d="M108 108c8-6 16-4 18 4" fill="none" stroke="#D97706" stroke-width="1.4"/>
    <path d="M196 48c-4 28-4 56 0 90" stroke="#4ADE80" stroke-width="2"/>
    <path d="M196 70c-16 4-22 14-18 22M196 86c16 2 24 12 20 20M196 104c-18 4-22 14-16 22M196 120c16 2 22 12 16 20" fill="none" stroke="#86EFAC" stroke-width="2"/>
    '''


@motif("h-sunlight")
def _():
    return f'''
    <circle cx="160" cy="86" r="28" fill="{GOLD}"/>
    <circle cx="160" cy="86" r="18" fill="{GOLD2}"/>
    <g stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round">
      <path d="M160 42v-14M160 130v14M116 86H100M220 86h16"/>
      <path d="M128 54l-10-10M192 54l10-10M128 118l-10 10M192 118l10 10"/>
    </g>
    <path d="M70 148h180" stroke="{CYAN}" stroke-width="1.4" opacity="0.5"/>
    '''


@motif("h-sigh")
def _():
    return f'''
    <path d="M70 100c20-28 40-28 60 0s40 28 60 0 40-28 60 0" fill="none" stroke="{CYAN}" stroke-width="3"/>
    <path d="M78 118c18-16 36-16 54 0s36 16 54 0 36-16 54 0" fill="none" stroke="{PURPLE}" stroke-width="2" opacity="0.8"/>
    <circle cx="118" cy="72" r="8" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    <circle cx="136" cy="64" r="5" fill="none" stroke="{GOLD2}" stroke-width="1.4"/>
    <path d="M150 78c18 10 28 10 46 0" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    '''


@motif("h-walk")
def _():
    return f'''
    <circle cx="148" cy="52" r="10" fill="{CREAM}"/>
    <path d="M148 64v32l-16 28M148 96l18 28M132 80h32" fill="none" stroke="{CYAN}" stroke-width="3" stroke-linecap="round"/>
    <path d="M86 140h148" stroke="{GOLD}" stroke-width="2"/>
    <circle cx="214" cy="78" r="16" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    <path d="M214 70v10l8 4" stroke="{GOLD}" stroke-width="1.6" fill="none"/>
    '''


@motif("h-humming")
def _():
    return f'''
    <ellipse cx="128" cy="96" rx="22" ry="30" fill="none" stroke="{PURPLE}" stroke-width="2.4"/>
    <path d="M150 96h18" stroke="{PURPLE}" stroke-width="2.4"/>
    <path d="M176 70c18 8 18 44 0 52" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <path d="M190 60c28 12 28 60 0 72" fill="none" stroke="{CYAN}" stroke-width="1.6" opacity="0.7"/>
    <path d="M204 50c38 16 38 76 0 92" fill="none" stroke="{GOLD}" stroke-width="1.4" opacity="0.6"/>
    <text x="118" y="102" fill="{GOLD}" font-size="16" font-family="Cinzel,serif">mmm</text>
    '''


@motif("h-tre")
def _():
    return f'''
    <circle cx="160" cy="92" r="48" fill="none" stroke="{PURPLE}" stroke-width="2"/>
    <circle cx="160" cy="92" r="4" fill="{GOLD}"/>
    <path d="M160 92V56" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>
    <path d="M160 92l28 16" stroke="{CYAN}" stroke-width="2.4" stroke-linecap="round"/>
    <path d="M112 92a48 48 0 0 1 96 0" fill="none" stroke="{GOLD}" stroke-width="6" opacity="0.35"/>
    <text x="160" y="156" text-anchor="middle" fill="{CREAM}" font-size="11" font-family="Raleway,sans-serif">08:00  to  19:00</text>
    '''


@motif("h-sugar")
def _():
    return f'''
    <path d="M118 58h36l8 86H110z" fill="#F8FAFC" opacity="0.9"/>
    <rect x="122" y="50" width="28" height="10" rx="2" fill="{CYAN}"/>
    <path d="M128 86h20M126 104h24" stroke="#F43F5E" stroke-width="3"/>
    <circle cx="206" cy="108" r="22" fill="#F43F5E" opacity="0.85"/>
    <path d="M206 92v32M190 108h32" stroke="#FFF" stroke-width="3"/>
    '''


@motif("h-upf")
def _():
    return f'''
    <rect x="96" y="58" width="70" height="84" rx="8" fill="#1F2937" stroke="{GOLD}" stroke-width="1.4"/>
    <rect x="108" y="72" width="46" height="10" fill="{PURPLE}"/>
    <rect x="108" y="90" width="46" height="6" fill="{MUTED}"/>
    <rect x="108" y="104" width="30" height="6" fill="{MUTED}"/>
    <rect x="184" y="70" width="54" height="64" rx="6" fill="#111827" stroke="{CYAN}" stroke-width="1.4"/>
    <circle cx="211" cy="102" r="14" fill="none" stroke="#F43F5E" stroke-width="2"/>
    <path d="M202 102h18" stroke="#F43F5E" stroke-width="2"/>
    '''


@motif("h-caffeine")
def _():
    return f'''
    <path d="M108 78h78c0 34-14 54-39 54s-39-20-39-54z" fill="#3F1D0F" stroke="{GOLD}" stroke-width="1.5"/>
    <path d="M186 90h14c8 0 12 8 12 14s-5 14-12 14h-10" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M128 62c6-12 16-12 22 0M148 58c6-12 14-12 20 0" fill="none" stroke="{CREAM}" stroke-width="1.4" opacity="0.7"/>
    <circle cx="226" cy="64" r="18" fill="none" stroke="{CYAN}" stroke-width="1.6"/>
    <path d="M226 54v12l8 4" stroke="{CYAN}" stroke-width="1.6" fill="none"/>
    '''


@motif("h-alcohol")
def _():
    return f'''
    <path d="M132 50h56l-10 36c0 16-8 24-18 24s-18-8-18-24z" fill="none" stroke="{PURPLE}" stroke-width="2"/>
    <path d="M160 110v28M142 146h36" stroke="{PURPLE}" stroke-width="2"/>
    <path d="M140 78h40" stroke="#F43F5E" stroke-width="2"/>
    <circle cx="214" cy="70" r="16" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    <path d="M206 70h16M214 62v16" stroke="{GOLD}" stroke-width="1.6"/>
    '''


@motif("h-oils")
def _():
    return f'''
    <path d="M118 70h50l10 70H108z" fill="#78350F" stroke="{GOLD}" stroke-width="1.4"/>
    <rect x="128" y="56" width="30" height="16" rx="3" fill="{GOLD}"/>
    <path d="M196 128c0-18 18-18 18 0 0 16-18 28-18 28s-18-12-18-28c0-18 18-18 18 0z" fill="#F97316"/>
    <path d="M188 86c10-16 28-10 24 8" fill="none" stroke="#FB923C" stroke-width="2"/>
    '''


@motif("f-40hz")
def _():
    return f'''
    <path d="M48 90h16l8-28 10 56 10-40 8 24 8-16 8 20h16" fill="none" stroke="{CYAN}" stroke-width="2.2"/>
    <path d="M176 90c8-24 16-24 24 0s16 24 24 0 16-24 24 0 16 24 24 0" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <text x="160" y="150" text-anchor="middle" fill="{GOLD}" font-size="18" font-family="Cinzel,serif">40 Hz</text>
    '''


@motif("f-binaural")
def _():
    return f'''
    <path d="M78 70c0 28 10 48 24 48s18-16 18-28-6-22-18-22-24 8-24 2z" fill="none" stroke="{PURPLE}" stroke-width="2"/>
    <path d="M242 70c0 28-10 48-24 48s-18-16-18-28 6-22 18-22 24 8 24 2z" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <path d="M118 96h84" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="4 4"/>
    <text x="160" y="92" text-anchor="middle" fill="{GOLD}" font-size="13" font-family="Cinzel,serif">10 Hz</text>
    <text x="86" y="150" fill="{PURPLE}" font-size="11" font-family="Raleway,sans-serif">200</text>
    <text x="214" y="150" fill="{CYAN}" font-size="11" font-family="Raleway,sans-serif">210</text>
    '''


@motif("f-noise")
def _():
    return f'''
    <path d="M40 100c10-20 18 20 28 0s18 20 28 0 18 20 28 0 18 20 28 0 18 20 28 0 18 20 28 0 18 20 28 0 18 20 28 0" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <path d="M40 118c12-10 20 10 32 0s20 10 32 0 20 10 32 0 20 10 32 0 20 10 32 0 20 10 32 0 20 10 32 0" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity="0.8"/>
    <text x="160" y="52" text-anchor="middle" fill="{CREAM}" font-size="12" font-family="Raleway,sans-serif">pink  /  brown</text>
    '''


@motif("f-vagal")
def _():
    return f'''
    <path d="M70 96c18-30 36 30 54 0s36 30 54 0 36 30 54 0" fill="none" stroke="{PURPLE}" stroke-width="2.4"/>
    <path d="M118 128c10-18 20 10 30-8 8-14 18 8 28-6 8-12 18 6 28-4" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <text x="160" y="52" text-anchor="middle" fill="{CYAN}" font-size="12" font-family="Raleway,sans-serif">HRV</text>
    '''


@motif("f-cymatics")
def _():
    return f'''
    <rect x="78" y="40" width="164" height="108" rx="8" fill="#111827" stroke="{GOLD}" stroke-width="1.4"/>
    <circle cx="160" cy="94" r="28" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    <circle cx="160" cy="94" r="14" fill="none" stroke="{PURPLE}" stroke-width="1.4"/>
    <path d="M160 66v56M132 94h56M140 74l40 40M180 74l-40 40" stroke="{GOLD}" stroke-width="1.1" opacity="0.8"/>
    <circle cx="160" cy="94" r="3" fill="{GOLD}"/>
    '''


@motif("f-schumann")
def _():
    return f'''
    <circle cx="160" cy="96" r="46" fill="none" stroke="{CYAN}" stroke-width="1.6"/>
    <ellipse cx="160" cy="96" rx="46" ry="18" fill="none" stroke="{PURPLE}" stroke-width="1.4"/>
    <ellipse cx="160" cy="96" rx="18" ry="46" fill="none" stroke="{PURPLE}" stroke-width="1.4"/>
    <path d="M70 96h20M230 96h20" stroke="{GOLD}" stroke-width="2"/>
    <text x="160" y="158" text-anchor="middle" fill="{GOLD}" font-size="13" font-family="Cinzel,serif">7.83 Hz</text>
    '''


@motif("f-solfeggio")
def _():
    return f'''
    <g fill="{GOLD}" font-family="Cinzel,serif" font-size="11" text-anchor="middle">
      <text x="70" y="70">174</text><text x="115" y="70">285</text><text x="160" y="70">396</text>
      <text x="205" y="70">417</text><text x="250" y="70">528</text>
      <text x="92" y="118">639</text><text x="137" y="118">741</text>
      <text x="182" y="118">852</text><text x="227" y="118">963</text>
    </g>
    <path d="M56 86h208" stroke="{PURPLE}" stroke-width="1.2" opacity="0.6"/>
    '''


@motif("f-432")
def _():
    return f'''
    <text x="108" y="100" text-anchor="middle" fill="{GOLD}" font-size="28" font-family="Cinzel,serif">432</text>
    <text x="212" y="100" text-anchor="middle" fill="{CYAN}" font-size="28" font-family="Cinzel,serif">440</text>
    <path d="M148 92h24" stroke="{CREAM}" stroke-width="1.4"/>
    <text x="160" y="140" text-anchor="middle" fill="{MUTED}" font-size="11" font-family="Raleway,sans-serif">Hz tuning</text>
    '''


@motif("f-bowls")
def _():
    return f'''
    <ellipse cx="128" cy="118" rx="46" ry="14" fill="#92400E"/>
    <path d="M82 118c0-28 20-48 46-48s46 20 46 48" fill="#B45309" stroke="{GOLD}" stroke-width="1.4"/>
    <ellipse cx="128" cy="70" rx="46" ry="12" fill="#D97706"/>
    <circle cx="214" cy="78" r="22" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M214 56v-12" stroke="{GOLD}" stroke-width="2"/>
    <path d="M236 78c12 8 12 20 0 28" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    '''


@motif("f-chakras")
def _():
    colors = ["#EF4444", "#F97316", "#EAB308", "#22C55E", "#06B6D4", "#6366F1", "#A855F7"]
    parts = []
    for i, c in enumerate(colors):
        y = 36 + i * 18
        parts.append(f'<circle cx="160" cy="{y}" r="7" fill="{c}"/>')
        if i < 6:
            parts.append(f'<path d="M160 {y+7}v4" stroke="{CREAM}" stroke-width="1.2" opacity="0.5"/>')
    return "\n".join(parts)


@motif("sf-temp")
def _():
    return f'''
    <rect x="150" y="42" width="20" height="78" rx="10" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="160" cy="128" r="16" fill="{CYAN_D}"/>
    <rect x="156" y="70" width="8" height="52" rx="4" fill="{GOLD}"/>
    <path d="M196 70c16 8 16 28 0 40" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M208 62c22 12 22 44 0 56" fill="none" stroke="{GOLD2}" stroke-width="1.5" opacity="0.7"/>
    <text x="96" y="100" fill="{CREAM}" font-size="14" font-family="Cinzel,serif">18 C</text>
    '''


@motif("sf-cherry")
def _():
    return f'''
    <circle cx="138" cy="108" r="22" fill="#BE123C"/>
    <circle cx="176" cy="116" r="20" fill="#E11D48"/>
    <path d="M138 86c8-22 28-28 40-18" fill="none" stroke="#4ADE80" stroke-width="2"/>
    <path d="M176 96c4-16 16-22 28-16" fill="none" stroke="#86EFAC" stroke-width="2"/>
    <ellipse cx="214" cy="78" rx="10" ry="6" fill="#4ADE80" transform="rotate(-20 214 78)"/>
    '''


@motif("sf-mag-gly")
def _():
    return f'''
    <rect x="96" y="70" width="54" height="54" rx="10" fill="#1E293B" stroke="{CYAN}" stroke-width="1.5"/>
    <text x="123" y="104" text-anchor="middle" fill="{CYAN}" font-size="18" font-family="Cinzel,serif">Mg</text>
    <rect x="170" y="70" width="54" height="54" rx="10" fill="#1E293B" stroke="{GOLD}" stroke-width="1.5"/>
    <text x="197" y="104" text-anchor="middle" fill="{GOLD}" font-size="16" font-family="Cinzel,serif">Gly</text>
    '''


@motif("sf-lux")
def _():
    return f'''
    <path d="M70 120c30-50 150-50 180 0" fill="none" stroke="{GOLD}" stroke-width="1.4" opacity="0.4"/>
    <circle cx="160" cy="78" r="16" fill="{GOLD}" opacity="0.35"/>
    <rect x="148" y="108" width="24" height="28" rx="3" fill="#1F2937" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M154 108v-10h12v10" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    <text x="160" y="156" text-anchor="middle" fill="{GOLD}" font-size="13" font-family="Cinzel,serif">&lt; 10 lux</text>
    '''


@motif("sf-nsdr")
def _():
    return f'''
    <rect x="78" y="96" width="164" height="36" rx="10" fill="#1E1B4B" stroke="{PURPLE}" stroke-width="1.4"/>
    <circle cx="112" cy="78" r="14" fill="{CREAM}"/>
    <path d="M96 114h128" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="214" cy="58" r="16" fill="none" stroke="#F43F5E" stroke-width="1.6"/>
    <path d="M206 50l16 16M222 50l-16 16" stroke="#F43F5E" stroke-width="1.6"/>
    '''


@motif("sf-ultradian")
def _():
    return f'''
    <path d="M48 120c20-50 40-50 60 0s40 50 60 0 40-50 60 0 40 50 44 0" fill="none" stroke="{CYAN}" stroke-width="2.2"/>
    <circle cx="108" cy="78" r="4" fill="{GOLD}"/>
    <circle cx="228" cy="78" r="4" fill="{GOLD}"/>
    <text x="160" y="156" text-anchor="middle" fill="{GOLD}" font-size="13" font-family="Cinzel,serif">90 min</text>
    '''


@motif("sf-residue")
def _():
    return f'''
    <rect x="70" y="58" width="80" height="52" rx="8" fill="#1E293B" stroke="{PURPLE}" stroke-width="1.4"/>
    <rect x="170" y="78" width="80" height="52" rx="8" fill="#1E293B" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M150 84h20" stroke="{GOLD}" stroke-width="2"/>
    <path d="M96 74h28M96 86h40M196 94h28M196 106h36" stroke="{MUTED}" stroke-width="2"/>
    '''


@motif("sf-theanine")
def _():
    return f'''
    <circle cx="124" cy="96" r="28" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="196" cy="96" r="28" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <text x="124" y="102" text-anchor="middle" fill="{CYAN}" font-size="12" font-family="Cinzel,serif">L-T</text>
    <text x="196" y="102" text-anchor="middle" fill="{GOLD}" font-size="12" font-family="Cinzel,serif">CAF</text>
    <text x="160" y="148" text-anchor="middle" fill="{CREAM}" font-size="12" font-family="Raleway,sans-serif">2 : 1</text>
    '''


@motif("sf-panoramic")
def _():
    return f'''
    <ellipse cx="160" cy="92" rx="70" ry="28" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="160" cy="92" r="12" fill="{PURPLE}"/>
    <circle cx="160" cy="92" r="5" fill="{GOLD}"/>
    <path d="M70 92H50M270 92h-20" stroke="{GOLD}" stroke-width="1.6"/>
    <text x="160" y="148" text-anchor="middle" fill="{CREAM}" font-size="12" font-family="Raleway,sans-serif">20-20-20</text>
    '''


@motif("sf-audio")
def _():
    return f'''
    <rect x="86" y="70" width="18" height="48" rx="3" fill="{PURPLE}"/>
    <rect x="112" y="54" width="18" height="80" rx="3" fill="{CYAN}"/>
    <rect x="138" y="78" width="18" height="40" rx="3" fill="{GOLD}"/>
    <rect x="164" y="62" width="18" height="64" rx="3" fill="{PURPLE}"/>
    <rect x="190" y="86" width="18" height="32" rx="3" fill="{CYAN}"/>
    <path d="M226 78c12 8 12 24 0 32" fill="none" stroke="{GOLD}" stroke-width="2"/>
    '''


@motif("hk-concrete")
def _():
    return f'''
    <rect x="78" y="58" width="164" height="78" rx="6" fill="#334155" stroke="{GOLD}" stroke-width="1.4"/>
    <path d="M110 58v78M160 58v78M210 58v78M78 97h164" stroke="#64748B" stroke-width="1.2"/>
    <path d="M148 88c8 6 8 16 0 22" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="152" cy="100" r="3" fill="{CYAN}"/>
    '''


@motif("hk-antikythera")
def _():
    return f'''
    <circle cx="160" cy="92" r="48" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <circle cx="160" cy="92" r="28" fill="none" stroke="{CYAN}" stroke-width="1.6"/>
    <circle cx="160" cy="92" r="8" fill="{PURPLE}"/>
    <g fill="{GOLD}">
      <circle cx="160" cy="48" r="4"/><circle cx="198" cy="70" r="4"/>
      <circle cx="198" cy="114" r="4"/><circle cx="160" cy="136" r="4"/>
      <circle cx="122" cy="114" r="4"/><circle cx="122" cy="70" r="4"/>
    </g>
    <path d="M160 92l22-16" stroke="{CREAM}" stroke-width="1.6"/>
    '''


@motif("hk-damascus")
def _():
    return f'''
    <path d="M70 118 L230 52 l16 10 L86 128z" fill="#94A3B8"/>
    <path d="M86 112 L214 58" stroke="#0F172A" stroke-width="2"/>
    <path d="M96 118 L224 64" stroke="#E2E8F0" stroke-width="1.4"/>
    <path d="M106 124 L234 70" stroke="#0F172A" stroke-width="1.6"/>
    <rect x="62" y="118" width="28" height="14" rx="2" fill="{GOLD}" transform="rotate(-22 76 125)"/>
    '''


@motif("hk-epidaurus")
def _():
    return f'''
    <path d="M60 130c20-8 40-8 60 0s40 8 60 0 40-8 60 0" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M70 114c20-8 40-8 60 0s40 8 60 0 40-8 50 0" fill="none" stroke="{CYAN}" stroke-width="1.6"/>
    <path d="M80 98c20-8 40-8 60 0s40 8 60 0 30-8 40 0" fill="none" stroke="{PURPLE}" stroke-width="1.4"/>
    <circle cx="160" cy="70" r="8" fill="{GOLD}"/>
    <path d="M160 78v12" stroke="{GOLD}" stroke-width="2"/>
    '''


@motif("hk-hypogeum")
def _():
    return f'''
    <path d="M70 140 V80 c0-28 40-48 90-48s90 20 90 48v60" fill="#1E293B" stroke="{GOLD}" stroke-width="1.5"/>
    <ellipse cx="160" cy="108" rx="36" ry="22" fill="#0F172A" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M124 108c12-16 60-16 72 0" fill="none" stroke="{PURPLE}" stroke-width="1.4"/>
    <text x="160" y="114" text-anchor="middle" fill="{GOLD}" font-size="12" font-family="Cinzel,serif">110 Hz</text>
    '''


@motif("hk-finsen")
def _():
    return f'''
    <circle cx="160" cy="70" r="20" fill="{GOLD}"/>
    <path d="M160 96v18" stroke="{GOLD}" stroke-width="2"/>
    <rect x="118" y="114" width="84" height="28" rx="6" fill="#1E293B" stroke="{CYAN}" stroke-width="1.4"/>
    <circle cx="160" cy="128" r="8" fill="none" stroke="{CYAN}" stroke-width="1.6"/>
    <path d="M96 70h28M196 70h28M118 42l16 16M202 42l-16 16" stroke="{GOLD2}" stroke-width="1.6"/>
    '''


@motif("hk-tesla")
def _():
    return f'''
    <rect x="148" y="118" width="24" height="22" fill="#334155"/>
    <path d="M160 118 V70" stroke="{CYAN}" stroke-width="3"/>
    <circle cx="160" cy="62" r="10" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M160 52c-18-18-8-28 0-18 8-10 18 0 0 18" fill="none" stroke="{PURPLE}" stroke-width="1.5"/>
    <path d="M132 86c-16 8-16 24 0 32M188 86c16 8 16 24 0 32" fill="none" stroke="{GOLD}" stroke-width="1.4"/>
    '''


@motif("hk-ferment")
def _():
    return f'''
    <path d="M118 58h84v18l-10 70H128L118 76z" fill="#14532D" stroke="{GOLD}" stroke-width="1.4"/>
    <rect x="126" y="50" width="68" height="14" rx="3" fill="{GOLD}"/>
    <circle cx="146" cy="100" r="4" fill="{CYAN}"/>
    <circle cx="168" cy="112" r="3.5" fill="{GOLD2}"/>
    <circle cx="156" cy="124" r="3" fill="{PURPLE}"/>
    <path d="M140 86c8 6 24 6 32 0" fill="none" stroke="#86EFAC" stroke-width="1.4"/>
    '''


@motif("b-walker")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#1E1B4B" stroke="{GOLD}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{PURPLE}" stroke-width="2"/>
    <path d="M168 78c-10 0-16 8-16 16s8 14 18 12c-12 2-22-6-22-18s10-20 20-10z" fill="{GOLD}"/>
    <text x="168" y="132" text-anchor="middle" fill="{CREAM}" font-size="9" font-family="Raleway,sans-serif">SLEEP</text>
    '''


@motif("b-panda")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#0F172A" stroke="{CYAN}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{CYAN_D}" stroke-width="2"/>
    <circle cx="168" cy="88" r="18" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <path d="M168 88V76M168 88l10 6" stroke="{GOLD}" stroke-width="1.6"/>
    '''


@motif("b-nestor")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#082F49" stroke="{CYAN}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{CYAN}" stroke-width="2"/>
    <path d="M140 96c10-18 20 18 30 0s20 18 30 0" fill="none" stroke="{GOLD}" stroke-width="2"/>
    '''


@motif("b-bulsiewicz")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#14532D" stroke="#4ADE80" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="#22C55E" stroke-width="2"/>
    <path d="M148 118c8-28 20-40 36-48" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <circle cx="186" cy="68" r="6" fill="#86EFAC"/>
    '''


@motif("b-sonnenburg")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#1E293B" stroke="{PURPLE}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{PURPLE_D}" stroke-width="2"/>
    <circle cx="156" cy="92" r="8" fill="{CYAN}"/>
    <circle cx="176" cy="84" r="6" fill="{GOLD}"/>
    <circle cx="170" cy="106" r="7" fill="#4ADE80"/>
    '''


@motif("b-levitin")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#2E1065" stroke="{GOLD}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{PURPLE}" stroke-width="2"/>
    <path d="M150 108c0-16 8-16 8 0s8 16 8 0 8-16 8 0" fill="none" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="176" cy="78" r="8" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    '''


@motif("b-sacks")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#1E1B4B" stroke="{CYAN}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{CYAN_D}" stroke-width="2"/>
    <path d="M146 100c8-20 16 12 24-8 6-14 14 8 22-4" fill="none" stroke="{GOLD}" stroke-width="2"/>
    <circle cx="168" cy="78" r="10" fill="none" stroke="{PURPLE}" stroke-width="1.5"/>
    '''


@motif("b-newport")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#111827" stroke="{GOLD}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{GOLD}" stroke-width="2"/>
    <rect x="144" y="70" width="48" height="8" rx="2" fill="{CYAN}"/>
    <rect x="144" y="86" width="36" height="8" rx="2" fill="{PURPLE}"/>
    <rect x="144" y="102" width="42" height="8" rx="2" fill="{MUTED}"/>
    '''


@motif("b-marchant")
def _():
    return f'''
    <rect x="108" y="42" width="104" height="108" rx="6" fill="#0C4A6E" stroke="{GOLD}" stroke-width="1.5"/>
    <path d="M124 42v108" stroke="{CYAN}" stroke-width="2"/>
    <circle cx="168" cy="92" r="20" fill="none" stroke="{GOLD}" stroke-width="1.6"/>
    <circle cx="168" cy="92" r="8" fill="none" stroke="{CYAN}" stroke-width="1.4"/>
    <path d="M168 92l12-8" stroke="{CREAM}" stroke-width="1.4"/>
    '''


def render(cid):
    fn = MOTIFS.get(cid)
    if not fn:
        raise KeyError(cid)
    uid = cid.replace("-", "")
    return frame(fn(), uid)
