"""Generate deterministic, self-contained vector portraits of the eight planets."""
from math import sin
from random import Random

PALETTES = {
    'mercury': ('#827e78', '#b0a497', '#514a46', '#d9ccc0', '#95918c'),
    'venus': ('#c99058', '#ffdf9f', '#9c5135', '#ffe6bc', '#dfaa68'),
    'earth': ('#185789', '#e0f8ff', '#123756', '#89cfff', '#749768'),
    'mars': ('#b85d3b', '#edaa77', '#692d26', '#ffd1a0', '#cb6e4d'),
    'jupiter': ('#c6a085', '#fae3ce', '#8d5243', '#ffe1bf', '#b88169'),
    'saturn': ('#c8a17d', '#f0d8ae', '#9f745b', '#ffe2b7', '#d2b492'),
    'uranus': ('#5baab1', '#bfe9e7', '#478894', '#bdfff5', '#7bc4c9'),
    'neptune': ('#375a9e', '#adc7fb', '#21356f', '#9db2ff', '#547dc4'),
}


def orbit_bands(rng, colors, amount, opacity):
    parts = []
    for i in range(amount):
        y = 37 + i * 228 / amount + rng.uniform(-1.6, 1.6)
        width = rng.uniform(0.45, 4.4)
        color = rng.choice(colors)
        bow = 11 + 7 * sin(y / 40)
        parts.append(f'<path d="M179 {y:.1f} Q300 {y+bow:.1f} 421 {y-3:.1f}" fill="none" stroke="{color}" stroke-width="{width:.1f}" opacity="{rng.uniform(.16, opacity):.2f}"/>')
    return ''.join(parts)


def craters(rng, light, dark, amount):
    parts = []
    for _ in range(amount):
        x, y = rng.uniform(190, 412), rng.uniform(44, 249)
        rx = rng.uniform(1.6, 14)**1.07
        ry = rx * rng.uniform(.46, .88)
        parts.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rng.randrange(-38, 39)})" opacity="{rng.uniform(.12, .50):.2f}"><ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="{dark}"/><path d="M{-rx:.1f} 0 A{rx:.1f} {ry:.1f} 0 0 0 {rx:.1f} 0" fill="none" stroke="{light}" stroke-width=".8"/></g>')
    return ''.join(parts)


def clouds(rng, color, amount):
    parts = []
    for _ in range(amount):
        x, y = rng.uniform(192, 405), rng.uniform(48, 247)
        span = rng.uniform(12, 92)
        rise = rng.uniform(-16, 16)
        parts.append(f'<path d="M{x:.1f} {y:.1f} q{span*.23:.1f} {rise:.1f} {span*.46:.1f} {rise*.4:.1f}t{span*.54:.1f} {rise*-.32:.1f}" fill="none" stroke="{color}" stroke-width="{rng.uniform(.5, 3.2):.1f}" stroke-linecap="round" opacity="{rng.uniform(.06, .32):.2f}"/>')
    return ''.join(parts)


def rings(front):
    parts = []
    for i in range(39):
        if 23 <= i <= 26:
            continue  # Cassini Division, exaggerated for a thumbnail.
        rx = 128 + i * 1.92
        ry = rx * .258
        color = ('#9b7792', '#c19382', '#e4bb98', '#e6d1b1', '#af8877')[i % 5]
        opacity = (.20 + .35 * sin(i * .12)**2) * (1 if front else .64)
        parts.append(f'<path d="M{-rx:.2f} 0 A{rx:.2f} {ry:.2f} 0 0 {int(not front)} {rx:.2f} 0" stroke="{color}" stroke-width="{1.5 + i % 3 * .5}" opacity="{opacity:.2f}"/>')
    return '<g transform="translate(300 150) rotate(-17)" fill="none">'+''.join(parts)+'</g>'


def portrait(slug):
    base, light, dark, rim, tint = PALETTES[slug]
    rng = Random(slug)
    surface = ''
    if slug in ('mercury', 'mars'):
        surface = craters(rng, light, dark, 120 if slug == 'mercury' else 54)
    if slug == 'mercury':
        surface += '<g transform="rotate(-19 260 113)"><ellipse cx="260" cy="113" rx="30" ry="23" fill="#585354" opacity=".45"/><ellipse cx="259" cy="112" rx="28" ry="21" stroke="#c2ac91" stroke-width="1.7" opacity=".5"/><ellipse cx="260" cy="113" rx="21" ry="16" stroke="#646164" stroke-width="1.8" opacity=".54"/></g>'
    if slug == 'mars':
        surface = '<path d="M192 163q41-21 67 5t59 6q16-7 65 9l18 34-44 30-91-20-13-28-76-9z" fill="#67392f" opacity=".56"/><path d="M237 66q65-41 120 3l-29 2-12 10-29-5-15 6z" fill="#fff0db" opacity=".84"/>' + surface + '<path d="M263 165q29 14 65 11t37 8" stroke="#492c2c" stroke-width="2.4" fill="none" opacity=".7"/>'
    if slug == 'earth':
        surface = ('<path d="M198 111l16-29 23-11 9 6 10-3 22 12 21 3 12 13-13 11-22 2-9 13-18 5-4 15 11 7-9 5-16-12-7-17-14-3z M254 156l14 3 10 11 20 5 16 16-9 14-13 7-7 24-11 12-8-10 2-18-12-20-5-18z M279 65l14-10 21 6 8 11-16 13-15-4z M324 99l13-13 13 7 15-11 25 6 16 21-9 13-20 4-14 15-15-4-8-13-19-4z M330 131l20 5 15 15-5 22-15 31-11-6-1-20-13-12-4-17z" fill="#708960"/>'
                   '<path d="M213 113l30-19 18 5-13 12-16 7z M323 143l18-8 18 16-8 12-22-5z M261 180l28 2 14 12-14 18-8-13z" fill="#aeb17d" opacity=".76"/>')
        surface += clouds(rng, light, 100) + '<path d="M229 69q62-41 119-11l-21 13-29-6-28-1z M225 232q38 18 82 13l44-11-12 16-60 9-45-12z" fill="#daf2f8" opacity=".86"/>'
    if slug in ('venus', 'jupiter', 'saturn', 'uranus', 'neptune'):
        surface = orbit_bands(rng, (light, dark, tint), 53, .63 if slug in ('jupiter', 'saturn') else .37)
    if slug in ('venus', 'neptune'):
        surface += clouds(rng, light, 52)
    if slug == 'jupiter':
        surface += '<g transform="rotate(-7 321 180)"><ellipse cx="321" cy="178" rx="37" ry="14" fill="#784139" opacity=".52"/><ellipse cx="322" cy="178" rx="31" ry="11.4" fill="#b86854"/><ellipse cx="327" cy="178" rx="19" ry="6.7" fill="#dc997d"/><path d="M303 179q12-11 31-3m-22 6q11 4 20-2" fill="none" stroke="#f5ba99" stroke-width="1.25" opacity=".8"/></g>'
    if slug == 'neptune':
        surface += '<ellipse cx="277" cy="177" rx="20" ry="7" fill="#172c67" opacity=".67"/><path d="M252 184q26 11 48-3" fill="none" stroke="#bfdefa" stroke-width="1.5" opacity=".54"/>'
    if slug == 'uranus':
        surface += '<ellipse cx="269" cy="143" rx="40" ry="93" fill="#daf7e8" opacity=".09" transform="rotate(-30 269 143)"/>'
    rear, front = (rings(False), rings(True)) if slug == 'saturn' else ('', '')
    tilt = {'venus': -23, 'saturn': -17, 'uranus': 63, 'neptune': -14}.get(slug, -9)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" fill="none">
<defs>
<clipPath id="limb"><circle cx="300" cy="150" r="104"/></clipPath>
<radialGradient id="surface" cx="34%" cy="29%" r="76%"><stop stop-color="{light}"/><stop offset=".46" stop-color="{base}"/><stop offset="1" stop-color="{dark}"/></radialGradient>
<radialGradient id="halo"><stop offset=".54" stop-color="{rim}" stop-opacity="0"/><stop offset=".70" stop-color="{rim}" stop-opacity=".18"/><stop offset="1" stop-color="{rim}" stop-opacity="0"/></radialGradient>
<radialGradient id="shade" cx="30%" cy="27%" r="72%"><stop offset=".31" stop-color="#06080e" stop-opacity="0"/><stop offset=".57" stop-color="#06080e" stop-opacity=".16"/><stop offset=".76" stop-color="#06080e" stop-opacity=".51"/><stop offset="1" stop-color="#06080e" stop-opacity=".96"/></radialGradient>
<linearGradient id="rim" x2=".8" y2="1"><stop stop-color="{rim}" stop-opacity=".75"/><stop offset=".68" stop-color="{rim}" stop-opacity=".08"/></linearGradient>
</defs>
<circle cx="300" cy="150" r="143" fill="url(#halo)"/>
{rear}<circle cx="300" cy="150" r="104" fill="url(#surface)"/>
<g clip-path="url(#limb)"><g transform="rotate({tilt} 300 150)">{surface}</g><circle cx="300" cy="150" r="105" fill="url(#shade)"/></g>
<circle cx="300" cy="150" r="103" stroke="url(#rim)" stroke-width="1.5"/>{front}
</svg>'''
