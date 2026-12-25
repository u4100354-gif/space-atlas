"""Self-contained SVG exhibit plates for the mission and deep-sky chapters."""
from math import cos, pi, sin
from random import Random


def plate(height, title, description, defs, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {height}" fill="none" role="img" aria-labelledby="title description">
<title id="title">{title}</title><desc id="description">{description}</desc>
<defs>{defs}</defs>
{content}
</svg>
'''


def linear(name, stops, x='100%', y='100%'):
    offsets = ''.join(f'<stop offset="{at}" stop-color="{ink}" stop-opacity="{alpha}"/>'
                      for at, ink, alpha in stops)
    return f'<linearGradient id="{name}" x2="{x}" y2="{y}">{offsets}</linearGradient>'


def radial(name, stops, cx='50%', cy='50%', r='50%'):
    offsets = ''.join(f'<stop offset="{at}" stop-color="{ink}" stop-opacity="{alpha}"/>'
                      for at, ink, alpha in stops)
    return f'<radialGradient id="{name}" cx="{cx}" cy="{cy}" r="{r}">{offsets}</radialGradient>'


def glow(name, ink, alpha):
    return radial(name, [(0, ink, alpha), (.53, ink, alpha * .45), (1, ink, 0)])


def stars(seed, width=600, height=320, count=70):
    rng = Random(seed)
    return '<g fill="#d7dfed">' + ''.join(
        f'<circle cx="{rng.uniform(10, width-10):.1f}" cy="{rng.uniform(9, height-9):.1f}" '
        f'r="{rng.choice([.43, .54, .64, .82, 1.16])}" opacity="{rng.uniform(.15, .64):.2f}"/>'
        for _ in range(count)) + '</g>'


def spark(x, y, radius, ink='#eaf3ff'):
    return (f'<g transform="translate({x} {y})" fill="{ink}">'
            f'<path d="M{-radius} 0 Q-1 -1 0 {-radius * .82:g} Q1 -1 {radius} 0 '
            f'Q1 1 0 {radius * .82:g} Q-1 1 {-radius} 0Z" opacity=".65"/>'
            '<circle r="1.5"/></g>')


METALS = (
    linear('alloy', [(0, '#f9eee0', 1), (.28, '#d3d8df', 1), (.48, '#717f94', 1),
                     (.65, '#b7bdc7', 1), (1, '#303946', 1)])
    + linear('steel', [(0, '#c0c9d3', 1), (.24, '#75879b', 1), (.64, '#465368', 1), (1, '#1c232e', 1)])
    + linear('gold', [(0, '#fff0c7', 1), (.20, '#f4d184', 1), (.51, '#b5773e', 1),
                     (.68, '#ddaa64', 1), (1, '#624024', 1)])
    + linear('foil', [(0, '#fff0ce', 1), (.27, '#ad7842', 1), (.52, '#efc582', 1),
                     (.66, '#92603a', 1), (1, '#d2a86c', 1)])
    + linear('cells', [(0, '#5c81b1', 1), (.42, '#323d70', 1), (1, '#171b3a', 1)])
    + radial('sphere', [(0, '#fff8e8', 1), (.28, '#ccd7e2', 1), (.53, '#7c8c9f', 1),
                        (.71, '#374352', 1), (.89, '#202733', 1), (1, '#505a67', 1)], '31%', '25%', '80%')
    + radial('dish', [(0, '#5d6d82', 1), (.32, '#a4b4c6', 1), (.73, '#d4d5d7', 1),
                      (1, '#eef1ee', 1)], '49%', '48%', '63%')
    + '<pattern id="cell-grid" width="8" height="6" patternUnits="userSpaceOnUse"><path d="M0 6V0H8" fill="none" stroke="#a1b6d2" stroke-width=".6" opacity=".7"/></pattern>'
)


def sputnik():
    return '''
<g transform="rotate(-11 350 112)">
 <g stroke-linecap="round">
  <path d="M311 95 106 40 M300 116 77 112 M309 132 95 202 M323 145 140 239" stroke="#425568" stroke-width="3.9"/>
  <path d="M311 94 106 40 M300 115 77 111 M309 131 95 201 M323 144 140 238" stroke="url(#alloy)" stroke-width="1.7"/>
  <path d="m299 91 29 12m-32 11 29 1m-24 20 29-9m-20 22 28-14" stroke="#939aa3" stroke-width="5"/>
 </g>
 <circle cx="350" cy="112" r="55" fill="url(#sphere)" stroke="#a9b6c6" stroke-width="1"/>
 <path d="M314 70c-10 16 1 37 24 50 27 15 47 16 63 11" stroke="#242d3a" stroke-width="2"/>
 <path d="M313 69c-10 16 1 35 25 49 25 15 47 17 62 12" stroke="#d8dce0" stroke-width="1.2"/>
 <path d="M301 106a50 50 0 0 1 50-47m15 102a53 53 0 0 0 39-53" stroke="#e0e2de" opacity=".62"/>
 <path d="M315 85c3-8 9-13 17-16m-21 25v4" stroke="#fff2de" stroke-width="2.5" opacity=".74"/>
 <g fill="#2d3745" stroke="#bac2c8" stroke-width=".8"><circle cx="317" cy="102" r="2.3"/><circle cx="331" cy="115" r="2.3"/><circle cx="353" cy="127" r="2.3"/><circle cx="379" cy="133" r="2.3"/></g>
</g>'''


def vostok():
    return '''
<g transform="rotate(-24 300 140)">
 <path d="m348 112 75-29m-74 68 78 34m-137-79-21-49m14 99-23 55" stroke="#adb9c8" stroke-width="1.6"/>
 <path d="m198 116-19 10v37l19 10 23-13v-31z" fill="url(#steel)" stroke="#8693a2"/>
 <ellipse cx="181" cy="144" rx="8" ry="19" fill="#171d25" stroke="#b0a7a0" stroke-width="2"/>
 <path d="m207 94 119 27v46l-119 29-15-16v-68z" fill="url(#steel)" stroke="#a5aab0" stroke-width="1.4"/>
 <path d="m207 94 119 27-16 12-111-16zm-8 72 110-13 17 14-119 29-15-16z" fill="url(#alloy)"/>
 <path d="M202 123l107 15m-106-1 105 7m-105 9 102-5m-105 25 104-17m-100 24 101-20" stroke="#263248" opacity=".65"/>
 <path d="M207 98q-16 39 0 96m103-76v51" stroke="#b9c0bc" stroke-width="2"/>
 <path d="M210 113q42-3 81 22m-81 26q49 6 84-15" stroke="#d0a773" stroke-width="2.4"/>
 <rect x="224" y="132" width="33" height="21" rx="2" fill="#414c59" stroke="#a8bac9"/>
 <path d="M230 137h21m-21 5h21m-21 5h21" stroke="#a8bac9" opacity=".64"/>
 <circle cx="345" cy="144" r="55" fill="url(#sphere)" stroke="#aab7c7" stroke-width="1.2"/>
 <path d="M309 103c-3 23 10 47 32 60 20 12 38 15 51 10m-95-54a56 56 0 0 1 64-28" stroke="#dce2e2" opacity=".6"/>
 <ellipse cx="358" cy="125" rx="24" ry="21" fill="#333d49" stroke="url(#alloy)" stroke-width="4" transform="rotate(25 358 125)"/>
 <ellipse cx="360" cy="125" rx="11" ry="10" fill="#142436" stroke="#8499ad" stroke-width="1.5"/>
 <path d="m353 125 10-5" stroke="#cce9ee" opacity=".79" stroke-width="1.4"/>
 <ellipse cx="376" cy="160" rx="9" ry="7" fill="#263441" stroke="#8ca2b2"/>
 <path d="m311 154 6 4m4 4 6 4m6 4 6 4" stroke="#f0b683" stroke-width="1.4"/>
</g>'''


def apollo():
    return '''
<path d="M64 250q118-25 220-19 121-10 257 14m-448 11 87-11 29 2m185-5 87 10 36-2" stroke="#b9a79a" opacity=".2"/>
<ellipse cx="307" cy="235" rx="154" ry="15" fill="url(#landing-shadow)"/>
<g stroke-linejoin="round">
 <path d="M278 163 254 208m77-48 31 45m-100-17 22-12m40-1 30 13" stroke="#9f906e" stroke-width="3"/>
 <path d="M244 207q12-7 23 0l4 4h-30zM345 205q11-7 25 0l4 5h-33z" fill="url(#gold)" stroke="#938471"/>
 <path d="m287 192 36-1-2 17-29 1z" fill="#303238" stroke="#8c9299"/>
 <path d="m238 155 45-25 66 4 30 25-20 38-42 13-61-13z" fill="url(#foil)" stroke="#c6aa76" stroke-width="1.2"/>
 <path d="m239 156 49 14 32-13 57 3-19 37-41 13-61-13z" fill="url(#gold)"/>
 <path d="m288 169-1 35m32-47-2 52m-66-42 20 12-11 5 17 14m55-35 18 12-22 6 18 13m-90-9 28-3m48 9 22-7" stroke="#67472f" opacity=".65"/>
 <path d="m254 165-58 69m68-54-64 49m158-67 56 67m-60-49 56 44" stroke="#655a4f" stroke-width="6"/>
 <path d="m253 165-58 69m68-54-64 49m160-67 56 67m-60-49 56 44" stroke="url(#alloy)" stroke-width="3"/>
 <path d="M180 234q13-9 25-3l5 6-26 3-8-3zM401 231q13-9 27-3l6 5-21 6-13-3z" fill="url(#gold)" stroke="#c8a777"/>
 <path d="m281 146-13 74m23-71-12 70m0-61 10 1m-11 8 10 1m-12 8 10 1m-11 8 10 1m-12 8 10 1m-11 8 10 1m-12 8 10 1" stroke="#e1c7a2" stroke-width="1.7"/>
 <path d="m243 138 15-39 32-27 44 7 29 21-2 51-41 12-29-8-24 3z" fill="url(#steel)" stroke="#adb6bb" stroke-width="1.4"/>
 <path d="m258 99 32-27 30 16 13 50-13 25-29-8-24 3-24-20z" fill="url(#alloy)"/>
 <path d="m320 88 14-9 29 21-1 46-29-8z" fill="#4b5663"/>
 <path d="m258 100 20-5-8 21-18-2zm35-7 19 5 7 19-22-2z" fill="#121f2e" stroke="#788d9f" stroke-width="1.7"/>
 <path d="m257 109 12-8m31-2 12 9" stroke="#9cb8c9" stroke-width="1.4" opacity=".76"/>
 <path d="M275 148v-16l7-7 17 2 2 21-14 6z" fill="#64727c" stroke="#cacaca"/>
 <path d="m341 106 13 9v18l-13-4zm-79 15-11-2-3 8 10 4z" fill="#252f3c"/>
 <path d="M291 74V42m-12 5 12-5 16 8m41 40 20-27 12-5m-15 14 6-5" stroke="#aeb7bd" stroke-width="1.7"/>
 <ellipse cx="382" cy="57" rx="13" ry="5" transform="rotate(-27 382 57)" fill="url(#alloy)" stroke="#adb6bb"/>
 <path d="m242 141 17 12 8-2m52 10 23-7" stroke="#e0ba82" stroke-width="2"/>
</g>'''


def voyager():
    return '''
<g transform="rotate(-10 300 142)">
 <g stroke-linecap="round">
  <path d="m300 173 109 39 87 26m-198-68 114 33 84 35M284 173 150 230m134-53-134 53m152-76 152-27 65-16m-216 46 153-25 63-21" stroke="#9dadbb" stroke-width="1.3"/>
  <path d="m327 180 2 8 10-4 2 8 10-4 2 8 10-4 2 8 10-4 2 8 10-4 2 8 10-4 2 8 10-4" stroke="#9dadbb" stroke-width=".8"/>
  <path d="m150 229-48 12m39-9-3-5m-6 7-3-5m-5 7-3-5m-5 7-3-5" stroke="#7a8291" stroke-width="4.7"/>
  <path d="m453 131 6-10 17-3 7 7-4 11-20 5z" fill="url(#steel)" stroke="#a3aab6"/>
  <path d="m491 232 20 10m-2-4-3 8m-7-13-4 9" stroke="#b5a184" stroke-width="2"/>
 </g>
 <path d="m259 148 22-20 45 4 25 23-11 25-24 13-47-8-19-19z" fill="url(#steel)" stroke="#acb5bc" stroke-width="1.3"/>
 <path d="m250 165 23 2 13 21-17-3zm23 2 29-5 14 31-30-5zm29-5 28-9 10 27-24 13z" fill="#867259" opacity=".86"/>
 <path d="m315 149 16-28m-67 29-14-26m29 26-5-26m31 28 10-26" stroke="#a3b4c5" stroke-width="2"/>
 <circle cx="305" cy="173" r="13" fill="url(#gold)" stroke="#efd49a" stroke-width="1.1"/>
 <path d="M309 165a8 8 0 1 0 3 10m-2-5a5 5 0 1 0-3 8m-1-6h.1" stroke="#765339" opacity=".83"/>
 <g transform="rotate(-13 292 104)">
  <path d="M204 101q25 47 87 48 64 0 90-49z" fill="url(#steel)" stroke="#bbc8d2" stroke-width="1.2"/>
  <ellipse cx="292" cy="100" rx="90" ry="34" fill="url(#dish)" stroke="#e1e5e6" stroke-width="1.6"/>
  <path d="m209 89 81 36 80-40m-66-18-14 58m-59-13 59 13 72-7" stroke="#40576e" opacity=".56"/>
  <ellipse cx="290" cy="122" rx="10" ry="4" fill="#677889"/>
  <path d="m290 122-3-58m-64 39 64-39 63 42" stroke="#526376" stroke-width="1.4"/>
  <path d="m287 68-1-13m-5 3 14-1" stroke="#e0e4e4" stroke-width="2.4"/>
  <path d="M204 103q23 34 106 30" stroke="#eef0ed" stroke-width="1.8" opacity=".78"/>
 </g>
</g>'''


def hubble():
    return '''
<g transform="rotate(-22 300 140)">
 <path d="M296 106V67m0 110v35" stroke="#a0aab9" stroke-width="4"/>
 <path d="m247 45 97-11 12 45-97 10zm12 145 97-11 11 45-97 11z" fill="url(#cells)" stroke="#8a9fbc" stroke-width="1.5"/>
 <path d="m247 45 97-11 12 45-97 10zm12 145 97-11 11 45-97 11z" fill="url(#cell-grid)"/>
 <path d="m254 66 97-11m-42 30-11-46m-32 174 97-11m-42 29-11-46" stroke="#98aacc" stroke-width="1.1"/>
 <path d="m177 102 54-10 153 3v90l-152 4-55-11z" fill="url(#alloy)" stroke="#bdc6d5" stroke-width="1.2"/>
 <ellipse cx="178" cy="140" rx="16" ry="38" fill="url(#steel)" stroke="#b4c3d2"/>
 <path d="M171 114v53m7-58v63m6-54v44" stroke="#283747" opacity=".58"/>
 <path d="M232 92q-18 19-18 49t18 48m35-96q-18 20-18 48t18 47m63-94q-17 19-17 47t17 46m38-92q-16 21-16 47t16 43" stroke="#536275" stroke-width="2.2"/>
 <path d="M235 93q-18 20-18 48t18 47m35-94q-17 19-17 47t17 47m63-94q-16 20-16 47t16 45" stroke="#e7e9e9" opacity=".68"/>
 <path d="M236 109h138m-143 13h138m-151 40h143m-119 14h124" stroke="#dce6ed" opacity=".48"/>
 <rect x="229" y="132" width="22" height="24" rx="2" fill="#768390" stroke="#e6e6e3"/>
 <path d="M234 137h10m-10 5h10m-10 5h10m-10 5h10" stroke="#394759" stroke-width=".8"/>
 <path d="M272 133h34v17h-34z" fill="#e8e2d8" opacity=".91"/>
 <path d="M278 137h13m-13 4h13m-13 4h13" stroke="#ad665c" stroke-width="1.2"/>
 <path d="M278 136h5v6h-5z" fill="#536d94"/>
 <ellipse cx="385" cy="140" rx="27" ry="45" fill="url(#steel)" stroke="#d3dde1" stroke-width="2"/>
 <ellipse cx="388" cy="140" rx="21" ry="38" fill="#0c1521" stroke="#66788b" stroke-width="3"/>
 <ellipse cx="391" cy="141" rx="11" ry="25" fill="#172432"/>
 <path d="M386 109q-10 13-10 33m14-15q-4 13-1 30" stroke="#89b7cf" opacity=".6" stroke-width="1.4"/>
 <path d="m375 99 5-12 21-8 4 7-13 11z" fill="#707e8d" stroke="#bbc8d6"/>
 <ellipse cx="404" cy="71" rx="35" ry="12" transform="rotate(-21 404 71)" fill="url(#alloy)" stroke="#dce4e7" stroke-width="1.35"/>
 <path d="M374 81q20 4 53-16" stroke="#627187" stroke-width="1.2"/>
 <path d="m242 96-8-20 4-12m-4 12-15-6m4 110-16 19m0-7 10 7" stroke="#a6bac9" stroke-width="1.8"/>
</g>'''


def webb():
    segments = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if max(abs(q), abs(r), abs(q+r)) > 2 or (q, r) == (0, 0):
                continue
            x, y = 301 + q*25.5, 113 + (r+q/2)*29.445
            pts = ' '.join(f'{x+16.2*cos(t*pi/3):.1f},{y+16.2*sin(t*pi/3):.1f}' for t in range(6))
            shade = (3*q+r) % 5
            segments.append(f'<polygon points="{pts}" fill="url(#mirror-{shade})" stroke="#39271d" stroke-width="1.6"/>')
    return f'''
<g transform="rotate(-8 300 144)">
 <g stroke-linejoin="round">
  <path d="m121 195 77-39 169 4 113 40-134 50-109-9z" fill="#404056" stroke="#9e9ab4" stroke-width="1.1"/>
  <path d="m122 197 116 50 107 13 136-59-136 49-108-9zm11-10 110 51 101 13 126-54-126 43-101-6zm13-8 105 53 94 10 113-49-112 39-96-6zm16-6 96 51 90 10 97-44-97 36-91-8z" fill="url(#alloy)" stroke="#8b91a9" stroke-width=".7"/>
  <path d="m121 195 77-45 160 3 122 47-135 50-105-11z" fill="url(#shield)" stroke="#ccc7d8" stroke-width="1.4"/>
  <path d="m125 195 138 35 82 20-22-59-126-42m-6 12 132 30 150 9m-129 38 41-48 28-15m-175 60 31-35 28-38" stroke="#d1d3e2" opacity=".43"/>
  <path d="m263 188 8-20 68-5 15 23-19 23-48-5z" fill="url(#steel)" stroke="#b5bcc4"/>
  <path d="m345 189 52 19 38-9-41-19z" fill="url(#cells)" stroke="#bab6cb"/>
  <path d="m345 189 52 19 38-9-41-19z" fill="url(#cell-grid)"/>
  <path d="m284 174 10-25 32-10 12 33-16 19-26 1z" fill="url(#foil)" stroke="#a98353"/>
  <g transform="translate(13 -3) scale(.95 1)">
   <path d="M242 136l11-66 48-26 51 26 13 66-37 35h-49z" fill="#2b2528" stroke="#847561" stroke-width="1.3"/>
   <circle cx="301" cy="113" r="12" fill="#211b19" stroke="#a38256" stroke-width="1.4"/>
   {''.join(segments)}
   <path d="m248 131 55 18 48-21m-50-76 2 97" stroke="#27252a" stroke-width="3.7"/>
   <path d="m248 130 55 18 48-21m-50-75 2 96" stroke="#b5a78f" stroke-width="1.35"/>
   <ellipse cx="303" cy="148" rx="10.5" ry="5.6" fill="url(#steel)" stroke="#eddbb5" stroke-width="1.5"/>
  </g>
 </g>
</g>'''


CRAFT = {
    'sputnik': ('Спутник-1', 'Полированная сфера с четырьмя штыревыми антеннами.', '#5a7f9f', sputnik),
    'vostok-1': ('Восток-1', 'Сферический спускаемый аппарат с люком и конический приборный отсек.', '#6687a0', vostok),
    'apollo-11': ('Аполлон-11: лунный модуль «Орёл»', 'Гранёная кабина, посадочные опоры, лестница и ступень в золотистой теплоизоляции.', '#a77b60', apollo),
    'voyager-1': ('Вояджер-1', 'Параболическая антенна, штанги приборов и золотая пластинка на корпусе.', '#6787af', voyager),
    'hubble': ('Хаббл', 'Серебристая труба телескопа с открытой крышкой и двумя солнечными панелями.', '#6e82ac', hubble),
    'jwst': ('Космический телескоп имени Джеймса Уэбба', 'Восемнадцать золотых сегментов зеркала и пятислойный солнцезащитный экран.', '#8b7fa6', webb),
}


def mission_svg(slug):
    title, desc, tint, craft = CRAFT[slug]
    defs = METALS + glow('light', tint, .32)
    if slug == 'jwst':
        defs += linear('shield', [(0, '#a0a7c2', 1), (.25, '#ddd1db', 1), (.49, '#5c627e', 1),
                                   (.68, '#a29bb0', 1), (1, '#535771', 1)])
        for i, tone in enumerate(('#edbc6f', '#ffe1a2', '#c48d4b', '#f8d48e', '#bd8350')):
            defs += linear(f'mirror-{i}', [(0, '#fff0c7', 1), (.34, tone, 1),
                                           (.72, tone, 1), (1, '#946334', 1)])
    if slug == 'apollo-11':
        defs += glow('landing-shadow', '#080b14', .67)
    stage = f'''<ellipse cx="300" cy="142" rx="248" ry="132" fill="url(#light)"/>
{stars(slug, height=280, count=28)}
{craft()}'''
    return plate(280, title, desc, defs, stage)


def crater(x, y, rx, ry, tilt, opacity):
    return f'''<g transform="translate({x:.1f} {y:.1f}) rotate({tilt})" opacity="{opacity:.2f}">
<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="#323342"/>
<path d="M{-rx:.1f} 0A{rx:.1f} {ry:.1f} 0 0 0 {rx:.1f} 0" stroke="#fff1d8" stroke-width=".9"/>
<path d="M{-rx*.90:.1f} 0A{rx*.90:.1f} {ry*.80:.1f} 0 0 1 {rx*.90:.1f} 0" stroke="#2a2732" stroke-width=".8"/>
</g>'''


def lunar():
    rng = Random(81)
    pits = []
    for _ in range(175):
        x, y = rng.uniform(184, 416), rng.uniform(46, 278)
        if (x-298)**2 + (y-162)**2 < 114**2:
            size = rng.uniform(1.0, 8.5)**1.08
            pits.append(crater(x, y, size, size*rng.uniform(.40, .90), rng.randrange(-42, 34),
                               rng.uniform(.13, .50)*(1 if y > 165 else .57)))
    for x, y, rx, ry, tilt in [(265, 211, 15, 10, -13), (280, 152, 10, 8, 12), (319, 233, 12, 9, -8),
                                (249, 175, 8, 6, 7), (345, 162, 12, 10, 27), (283, 250, 10, 6, 12)]:
        pits.append(crater(x, y, rx, ry, tilt, .65))
    rays = []
    for i in range(23):
        angle = i / 23 * 2*pi + rng.uniform(-.1, .1)
        dx, dy = cos(angle)*rng.uniform(15, 95), sin(angle)*rng.uniform(15, 102)
        rays.append(f'<path d="M302 224q{dx*.34:.1f} {dy*.58:.1f} {dx:.1f} {dy:.1f}" '
                    f'stroke-width="{rng.uniform(.45, 2.1):.1f}" opacity="{rng.uniform(.09,.30):.2f}"/>')
    defs = ('<clipPath id="limb"><circle cx="298" cy="162" r="115"/></clipPath>'
            + radial('terrain', [(0, '#e7ddd1', 1), (.37, '#b8b3b4', 1), (.7, '#797988', 1),
                                 (1, '#5f6472', 1)], '32%', '27%', '76%')
            + radial('shadow', [(.30, '#080d18', 0), (.66, '#080e19', .12), (.86, '#080e19', .56),
                                (1, '#070a12', .93)], '30%', '29%', '75%')
            + linear('rim', [(0, '#fff4df', .86), (.49, '#d7d9e9', .19), (1, '#9eacc8', .06)])
            + glow('lunar-glow', '#9faeca', .21))
    return defs, f'''
<circle cx="298" cy="162" r="152" fill="url(#lunar-glow)"/>
<circle cx="298" cy="162" r="115" fill="url(#terrain)"/>
<g clip-path="url(#limb)">
 <path d="M195 130q8-30 30-42l10 8 18-10 15 5 11 14-14 12 1 16-15 14-3 18-16 11 3 16-14 7-18-26z
 M258 100l11-12 11 1 11-11 19 3 14 18-4 19 13 14-19 10-11-10-16 2-13-11v-11z
 M328 105l16-12 17 6 13 16-12 8 6 17-8 15-12-4-8-15-16-9z
 M332 149l12 4 10 13 17-9 13 6 4 11-16 16-6 15-29-2-11-18 6-14z
 M371 115q12-9 25-1l9 18-13 14-15-5-6-13z M257 166l17 2 13 11-8 13-19 6-11-8z" fill="#4f5262" opacity=".66"/>
 <path d="M202 138q11-30 29-39l15 3 15-5 8 8-14 12 1 15-14 9-6 21-13 12-12-7zm71-29 17-19 19 3 9 12-7 17-18 3-12-7zm70-5 15-4 12 14-11 8 1 18-12 2-10-17zm11 72 19-9 10 8-16 17-17 3-7-7z" fill="#727384" opacity=".61"/>
 <path d="M197 144l27-35 18-11m19 23 11 6 18 2 17 11m25-8 9 12 6 4m13 7 9-2 15 7m-134 14-4 13 13 13" stroke="#d7c9b7" stroke-width="1.5" opacity=".34"/>
 <g stroke="#f1e5d1" stroke-linecap="round">{''.join(rays)}</g>
 {''.join(pits)}
 {crater(302, 224, 8, 6.3, -13, .89)}
 <circle cx="298" cy="162" r="115" fill="url(#shadow)"/>
</g>
<circle cx="298" cy="162" r="114.5" stroke="url(#rim)" stroke-width="1.4"/>'''


def pluto():
    rng = Random(1930)
    texture = []
    for _ in range(165):
        x, y = rng.uniform(174, 394), rng.uniform(50, 271)
        if (x-283)**2 + (y-160)**2 >= 109**2:
            continue
        dx, dy = rng.uniform(1, 13), rng.uniform(-5, 3)
        texture.append(f'<path d="M{x:.1f} {y:.1f}q{dx*.5:.1f} {dy-2:.1f} {dx:.1f} {dy:.1f}" '
                       f'stroke="{rng.choice(["#3d262e", "#ecd1b2", "#824f3e"])}" '
                       f'stroke-width="{rng.uniform(.4, 2.1):.1f}" opacity="{rng.uniform(.10,.30):.2f}"/>')
    defs = ('<clipPath id="pluto-limb"><circle cx="283" cy="160" r="109"/></clipPath>'
            + radial('rust', [(0, '#efd5b6', 1), (.38, '#bd8e72', 1), (.72, '#8b543e', 1),
                              (1, '#482f34', 1)], '34%', '27%', '78%')
            + radial('ice', [(0, '#fff2d1', 1), (.6, '#e5cbb6', 1), (1, '#ae8490', 1)], '41%', '36%', '74%')
            + radial('charon', [(0, '#d7c8c0', 1), (.63, '#8a8088', 1), (1, '#363742', 1)], '34%', '28%', '76%')
            + radial('pluto-night', [(.34, '#0a0b17', 0), (.62, '#0d101d', .07),
                                     (.81, '#0d101d', .4), (1, '#080b14', .9)], '31%', '29%', '75%')
            + linear('pluto-rim', [(0, '#f7cab1', .89), (.51, '#eabcc6', .30), (1, '#694555', .02)])
            + glow('pluto-glow', '#b47869', .22))
    return defs, f'''
<circle cx="283" cy="160" r="145" fill="url(#pluto-glow)"/>
<circle cx="468" cy="127" r="28" fill="url(#charon)" stroke="#888394" stroke-width=".6"/>
<path d="M450 106q12-10 28-3l-5 8-11 4-7-2z" fill="#795259" opacity=".78"/>
<path d="m443 130 9-4 6 4 8-3 8 5 15-3" stroke="#cebdba" opacity=".62"/>
<circle cx="283" cy="160" r="109" fill="url(#rust)"/>
<g clip-path="url(#pluto-limb)">
 <path d="M166 165q23-16 49-15l24 8 24-7 29 22 9 36-15 37-26-10-37 3-16-14-29-9z" fill="#693a33" opacity=".76"/>
 <path d="M172 179l27-15 24 2 21 7 18-3 15 18 6 38-21-7-24 1-24-10-17-2z" fill="#502f35" opacity=".54"/>
 <path d="M222 68q23-9 43-8l19 13 27-4 15 12 21-2 11 17-34-1-15 13-33-11-21 7-12-9-29 4-22 12z" fill="#e6c2a1" opacity=".56"/>
 {''.join(texture)}
 <path d="M300 213c-15-17-27-30-47-43-19-14-28-28-23-46 6-21 36-29 53-12 8 6 13 16 17 25 11-13 20-20 35-23 26-5 36 12 30 30-6 16-21 31-29 38-11 11-25 19-36 31z" fill="url(#ice)"/>
 <path d="M297 207c-13-16-23-28-40-39-18-12-27-28-22-43 4-13 18-19 31-17 15 2 26 15 31 34l-6 17 12 23z" fill="#ecd9c2" opacity=".53"/>
 <path d="m303 145 12-10 16 4 14-10 12 4m-49 24 16-6 10 6 12-5m-43 25 13-9 13 1 11-9m-91-43 10-6 12 2 8 7 0 11-11 7-13-1-9-10z
 m-3 10-7 11 5 15 11 5 13-8 0-12m0 12 17-2 8 13-9 10-13 1-16-14m29 13 7 14 8 9 0 7" stroke="#a98480" stroke-width=".9" opacity=".64"/>
 <path d="m236 111-8 11-1 13 7 17 14 14 13 9 9 11 10 4m-44-79 4 8-10 9 8 10-2 10 11 4 1 13 14 3 3 13" stroke="#7f554c" stroke-width="1.45" opacity=".78"/>
 <circle cx="283" cy="160" r="109" fill="url(#pluto-night)"/>
</g>
<circle cx="283" cy="160" r="108.5" stroke="url(#pluto-rim)" stroke-width="1.5"/>'''


def orion():
    defs = (glow('hydrogen', '#c45783', .52) + glow('oxygen', '#77bcc7', .72)
            + glow('trapezium-glow', '#e8fbfa', .79) + glow('outflow', '#6b72ac', .40)
            + linear('front', [(0, '#1d2c4e', 0), (.27, '#6f385e', .52), (.46, '#d97e95', .72),
                               (.59, '#e1b9ab', .63), (.78, '#596b89', .34), (1, '#1b2644', 0)])
            + linear('dust', [(0, '#181b33', 0), (.38, '#1e1a2d', .88), (.61, '#292039', .98),
                              (1, '#513047', 0)], '27%', '100%')
            + linear('filament', [(0, '#fcd5be', 0), (.30, '#ea92a6', .58), (.68, '#a4e0d3', .74),
                                  (1, '#7a97bf', 0)]))
    return defs, f'''
<ellipse cx="243" cy="185" rx="215" ry="119" fill="url(#hydrogen)" transform="rotate(-21 243 185)"/>
<ellipse cx="371" cy="128" rx="190" ry="88" fill="url(#outflow)" transform="rotate(-27 371 128)"/>
<ellipse cx="312" cy="150" rx="118" ry="88" fill="url(#oxygen)" transform="rotate(-19 312 150)"/>
<path d="M68 256c38-76 90-39 107-86 10-28 15-46 53-52 34-6 38-22 72-48 46-35 101-38 163-18-32 4-60 13-74 33-18 26-36 23-58 26-35 5-48 25-58 55-13 37-41 44-78 43-51-3-88 33-127 47z" fill="url(#front)"/>
<path d="M115 232c51-24 36-68 76-67 24 1 38-5 49-25 10-17 28-19 41-18-16 10-15 43-39 57-24 15-42 1-63 15-18 12-36 30-64 38z" fill="#b45c7d" opacity=".48"/>
<path d="M126 279c45-37 67-41 129-37 81 5 59-60 124-90 51-23 91-7 147-44-29 52-74 70-118 72-48 3-59 40-92 63-55 38-100 17-190 36z" fill="url(#front)" opacity=".6"/>
<path d="M185 297c32-52 107-9 150-51 38-37 13-59 83-84 43-15 55-38 87-44-20 23-24 53-83 70-41 12-30 54-75 77-47 23-96 3-162 32z" fill="url(#dust)"/>
<path d="M391 26c-36 30-40 43-47 63-6 20-9 39-44 45 34-1 60-6 72-30 9-17 38-23 52-35l24-38z" fill="url(#dust)"/>
<path d="M135 222c45-13 46-33 69-36 42-4 53-9 68-36 9-16 17-25 38-32 32-10 47-26 67-46 13-13 33-17 55-22m-274 178c32-28 54-27 81-29 21-2 42-16 52-40 10-25 30-33 54-34 30-1 45-29 78-38m-270 181c62-36 85-10 131-24 36-11 40-37 63-60 29-31 73-19 125-58" stroke="url(#filament)" stroke-width="2.1"/>
<path d="M195 161c13-12 34-12 48-25 32-32 48-19 66-42m-108 84c28-2 52-9 63-34m-48 84c28 7 75-1 91-25 13-19 28-46 60-53m-56 91c13-5 28-17 41-36 15-21 29-24 44-29m17-78c19-6 29-8 43-19" stroke="url(#filament)" stroke-width="1.25" opacity=".77"/>
<path d="M95 237q43-9 61-39t62-32q19 0 38-17m-128 77q31-15 43-36t38-20m-32 13q12-7 31-8t40-15m29-24q48-16 58-44t56-37m-37 53q37-13 51-38m-5 86q35-9 56-19m-70 27q-22 6-38 29m18-25q17-11 35-13m-245 91q38-16 65-11m-32 12q38-9 54-5m-19 5q48 7 73-19m-121 36q38-16 80-15m76-53q26-17 42-32" stroke="url(#filament)" stroke-width=".95" opacity=".46"/>
<path d="M282 183c-11-8 8-21 11-31 8-25 27-13 46-23-28 23-20 48-57 54z" fill="#90cfc8" opacity=".34"/>
<ellipse cx="303" cy="150" rx="61" ry="42" fill="url(#trapezium-glow)" transform="rotate(-18 303 150)"/>
<g fill="#effcff"><circle cx="310" cy="145" r="2.3"/><circle cx="301" cy="149" r="1.6"/><circle cx="308" cy="155" r="1.7"/><circle cx="296" cy="155" r="1.2"/>
<circle cx="274" cy="160" r="1.2"/><circle cx="327" cy="168" r=".95"/><circle cx="341" cy="126" r="1.05"/><circle cx="256" cy="177" r=".8"/></g>
{spark(310, 145, 7)}{spark(173, 91, 4, '#e7d7ef')}{spark(458, 205, 4)}'''


def andromeda():
    rng = Random(31)
    knots = []
    for i in range(405):
        angle = rng.uniform(0, 2*pi)
        distance = rng.uniform(.29, 1)**.7 if i < 165 else rng.choice((.57, .74, .87, .92)) + rng.uniform(-.05, .05)
        x = cos(angle)*223*distance
        y = sin(angle)*79*distance + rng.uniform(-3.0, 3.0)
        if abs(y) < 4 and abs(x) < 25:
            continue
        knots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(.25, 1.04):.2f}" '
                     f'fill="{rng.choice(["#f8d6c1", "#a9c6dd", "#e5dde6"])}" opacity="{rng.uniform(.13,.55):.2f}"/>')
    defs = (radial('disk', [(0, '#fae4cd', .91), (.23, '#ac99ad', .82), (.54, '#667e9b', .61),
                           (.82, '#465878', .35), (1, '#405474', 0)], '50%', '49%')
            + radial('bulge', [(0, '#fff3d9', 1), (.15, '#ffeac7', .94), (.36, '#e0ad8b', .69),
                               (.67, '#a07b79', .28), (1, '#a07b79', 0)], '49%', '44%')
            + linear('band', [(0, '#24263b', 0), (.24, '#242137', .68), (.61, '#201c32', .89),
                              (.86, '#37314a', .41), (1, '#3d4c6f', 0)], '100%', '6%')
            + linear('arm', [(0, '#83a8c4', 0), (.24, '#9baad2', .44), (.55, '#bbadc5', .60),
                             (.83, '#81a2c3', .42), (1, '#829ac2', 0)], '100%', '4%')
            + glow('satellite', '#d7c3c5', .48))
    return defs, f'''
<g transform="translate(300 160) rotate(-21)">
 <ellipse rx="260" ry="95" fill="url(#disk)" opacity=".70"/>
 <ellipse rx="242" ry="82" fill="url(#disk)"/>
 <path d="M-242 12C-222-34-138-70-12-73 107-80 235-44 236-1 239 48 105 76-13 75-109 74-204 46-214 19
 M-222 27C-191 58-103 63-30 64 102 64 207 34 217 5 223-20 156-43 87-51-17-66-139-49-181-25
 M-168 36C-120 61 55 60 126 38 198 17 195 1 151-13 110-26 69-24 37-24
 M-205-1C-165-25-119-39-46-47 69-58 141-32 154-21" stroke="url(#arm)" stroke-width="4.3" opacity=".65"/>
 <path d="M-230 15C-188 49-71 50 42 43 138 37 231 12 223-10 217-36 130-57 77-57
 M-212 22C-194 37-117 42-49 42 91 37 182 18 193 0 203-16 145-30 119-32
 M-236 5C-209 18-179 23-153 25-116 30-76 30-28 26 33 19 111 19 149 0
 M-191-6C-170-25-108-46-11-46 55-48 104-38 123-34" stroke="url(#band)" stroke-width="6.5" opacity=".82"/>
 <ellipse cx="0" cy="-8" rx="101" ry="51" fill="url(#bulge)"/>
 <path d="M-205 18c59 30 153 29 235 19 79-9 144-22 167-38M-181 39c50 20 136 24 225 14 85-9 127-22 153-39" stroke="url(#band)" stroke-width="4.9"/>
 {''.join(knots)}
 <ellipse cx="0" cy="-7" rx="22" ry="13" fill="url(#bulge)" opacity=".92"/>
</g>
<ellipse cx="330" cy="96" rx="23" ry="16" fill="url(#satellite)"/><circle cx="330" cy="96" r="1.2" fill="#e5d4cf" opacity=".72"/>
<ellipse cx="206" cy="232" rx="24" ry="13" fill="url(#satellite)" transform="rotate(-20 206 232)"/>
{spark(129, 91, 4)}{spark(457, 219, 5, '#ecdcf0')}{spark(513, 111, 4)}'''


def m87():
    defs = (glow('space', '#775977', .32) + glow('hot-cloud', '#c65739', .53)
            + radial('ring', [(.40, '#05070c', 0), (.52, '#a73b33', .4), (.60, '#f88b51', .95),
                              (.68, '#ba4c37', .82), (.78, '#903c3a', .51), (1, '#633b4e', 0)])
            + radial('shadow', [(0, '#070910', 1), (.74, '#090911', 1), (1, '#0a090e', .34)])
            + linear('arc', [(0, '#9e4849', .14), (.24, '#ec754b', .74), (.47, '#ffca80', 1),
                             (.67, '#f69753', .98), (1, '#b94536', .12)], '76%', '100%')
            + linear('soft-arc', [(0, '#6b3b52', 0), (.25, '#bb5651', .37), (.6, '#ec733e', .54),
                                  (1, '#6a3648', 0)], '8%', '100%'))
    return defs, '''
<ellipse cx="299" cy="160" rx="241" ry="146" fill="url(#space)"/>
<ellipse cx="301" cy="188" rx="145" ry="106" fill="url(#hot-cloud)" transform="rotate(-14 301 188)"/>
<g transform="rotate(-12 300 160)">
 <ellipse cx="300" cy="160" rx="124" ry="121" fill="url(#ring)" opacity=".87"/>
 <ellipse cx="296" cy="155" rx="65" ry="63" fill="url(#shadow)"/>
 <path d="M220 132c8-39 60-68 99-63 41 5 76 31 84 64m-204 28c0 55 44 103 98 108 66 4 117-38 126-88" stroke="url(#soft-arc)" stroke-width="4.6" stroke-linecap="round"/>
 <path d="M219 157c0 44 36 86 77 89 49 5 89-33 91-75 3-22-6-41-18-55" stroke="url(#arc)" stroke-width="19" opacity=".35" stroke-linecap="round"/>
 <path d="M220 154c0 40 32 81 74 85 44 4 82-24 87-61 4-26-4-45-17-64" stroke="url(#arc)" stroke-width="10.5" opacity=".86" stroke-linecap="round"/>
 <path d="M226 168c5 40 34 62 69 65 41 4 73-22 78-57 2-16-1-32-8-44" stroke="url(#arc)" stroke-width="3.9" stroke-linecap="round"/>
 <path d="M229 195c12 28 35 42 61 45 22 3 46-7 61-21m-6 17c18-8 33-22 39-44" stroke="url(#arc)" stroke-width="2.2" opacity=".65" stroke-linecap="round"/>
 <path d="M242 107c17-16 40-25 69-24 19 1 42 10 56 25m-143 22c3-8 7-15 12-20" stroke="#bc6755" stroke-width="2.5" opacity=".50" stroke-linecap="round"/>
 <path d="M247 249q46 29 98 0m-121-13c-15-17-23-41-22-62m184 57q25-29 23-63" stroke="url(#soft-arc)" stroke-width="2.4"/>
</g>'''


DEEP_PLATES = {
    'moon': ('Луна', 'Освещённый диск Луны с базальтовыми морями и лучами кратеров.', lunar),
    'pluto': ('Плутон и Харон', 'Светлая область Томбо на фоне красноватой поверхности Плутона; вдали — Харон.', pluto),
    'orion': ('Туманность Ориона', 'Слои газа и пыли окружают четыре яркие звезды Трапеции.', orion),
    'andromeda': ('Галактика Андромеды', 'Наклонённый звёздный диск с тёмными пылевыми полосами и ярким ядром.', andromeda),
    'm87': ('Чёрная дыра M87*', 'Векторная иллюстрация, не снимок: тень окружена асимметричным кольцом излучения горячей плазмы.', m87),
}


def deep_svg(slug):
    title, desc, render = DEEP_PLATES[slug]
    defs, subject = render()
    return plate(320, title, desc, defs, stars(slug, count=36 if slug == 'm87' else 76) + subject)
