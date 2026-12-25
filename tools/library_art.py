"""Draw the library's editorial plates. Geometry is illustrative, not to scale."""
from html import escape
from math import cos, pi, sin
from random import Random


INK = '#100e19'
PAPER = '#f6effc'
LILAC = '#bdb3ff'
ICE = '#bfe9ed'
GOLD = '#ffc18f'


def path(d, fill='none', stroke='none', width=1, opacity=1, extra=''):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'opacity="{opacity:.2f}"{extra}/>')


def oval(x, y, rx, ry, fill='none', stroke='none', width=1, opacity=1):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity:.2f}"/>')


def disc(x, y, r, fill, opacity=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" opacity="{opacity:.2f}"/>'


def group(content, transform='', extra=''):
    return f'<g transform="{transform or "translate(0 0)"}"{extra}>{content}</g>'


def points_path(points, close=False):
    return 'M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in points) + ('Z' if close else '')


class Plate:
    def __init__(self, slug, accent, title):
        self.rng = Random(slug)
        self.prefix = f"library-{slug}"
        self.accent = accent
        self.title = title
        self.defs = []

    def gradient(self, kind, stops, attrs=''):
        ident = f'{self.prefix}-g{len(self.defs)}'
        contents = ''.join(f'<stop offset="{at}" stop-color="{color}" stop-opacity="{alpha}"/>'
                           for at, color, alpha in stops)
        self.defs.append(f'<{kind}Gradient id="{ident}"{attrs}>{contents}</{kind}Gradient>')
        return f'url(#{ident})'

    def radial(self, stops, attrs=''):
        return self.gradient('radial', stops, attrs)

    def linear(self, stops, attrs=''):
        return self.gradient('linear', stops, attrs)

    def clip(self, shape):
        ident = f'{self.prefix}-c{len(self.defs)}'
        self.defs.append(f'<clipPath id="{ident}">{shape}</clipPath>')
        return f' clip-path="url(#{ident})"'

    def air(self, x, y, rx, ry, color=None, alpha=.15):
        halo = self.radial(((0, color or self.accent, alpha), (.55, color or self.accent, alpha*.48),
                            (1, color or self.accent, 0)))
        return oval(x, y, rx, ry, halo)

    def stars(self, amount):
        return ''.join(disc(self.rng.uniform(22, 578), self.rng.uniform(16, 284),
                            self.rng.uniform(.5, 1.6), PAPER, self.rng.uniform(.16, .52))
                       for _ in range(amount))

    def globe(self, r, light, base, dark, surface='', rim=None):
        body = self.radial(((0, light, 1), (.49, base, 1), (1, dark, 1)),
                           ' cx="33%" cy="29%" r="75%"')
        shadow = self.radial(((.35, INK, 0), (.61, INK, .25), (1, INK, .94)),
                             ' cx="29%" cy="25%" r="78%"')
        edge = self.linear(((0, rim or light, .66), (.6, rim or light, .12), (1, rim or light, 0)),
                           ' x2="66%" y2="100%"')
        return (disc(0, 0, r, body) + group(surface, extra=self.clip(disc(0, 0, r, '#fff')))
                + disc(0, 0, r, shadow) + oval(0, 0, r, r, stroke=edge, width=1.5))

    def render(self, scene):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" fill="none" '
                f'color="{self.accent}" stroke-linecap="round" stroke-linejoin="round">'
                f'<title>{escape(self.title)}</title><defs>{"".join(self.defs)}</defs>{scene}</svg>')


def craters(plate, count, size, light, dark, lo=2, hi=22, opacity=.48):
    out = []
    for _ in range(count):
        x, y = (plate.rng.uniform(-size, size) for _ in range(2))
        r = plate.rng.uniform(lo**.5, hi**.5)**2
        ry = r*plate.rng.uniform(.48, .94)
        alpha = plate.rng.uniform(.18, opacity)
        out.append(group(oval(0, 0, r, ry, dark, opacity=alpha) +
                         path(f'M{-r:.1f} 0 A{r:.1f} {ry:.1f} 0 0 0 {r:.1f} 0',
                              stroke=light, width=1.35, opacity=alpha),
                         f'translate({x:.1f} {y:.1f}) rotate({plate.rng.randint(-48, 45)})'))
    return ''.join(out)


def veins(plate, count, extent, color, light, curve=18, width=1.2):
    out = []
    for i in range(count):
        y = (i / count - .52) * extent * 2 + plate.rng.uniform(-8, 8)
        k = plate.rng.uniform(-curve, curve)
        d = f'M{-extent:g} {y:.1f} q45 {k-11:.1f} 92 {k:.1f} t{extent*2-86:g} {-k+9:.1f}'
        out.extend((path(d, stroke=light, width=width+1.7, opacity=.20),
                    path(d, stroke=color, width=width*plate.rng.uniform(.6, 1.7),
                         opacity=plate.rng.uniform(.26, .75))))
    return ''.join(out)


# Each terrain has a primary landmark that remains legible when its microtexture disappears.
MOONS = {
    'europa': (318, 146, 104, -25, '#f1e6c7', '#c0b298', '#685957'),
    'titan': (294, 156, 88, -12, '#ffc874', '#b16528', '#532d28'),
    'enceladus': (264, 124, 83, -20, '#e0faff', '#88b9c7', '#415c76'),
    'io': (320, 158, 99, 6, '#ffe076', '#cdaa48', '#76463a'),
    'ceres': (282, 152, 96, -8, '#c6b7b0', '#6a6267', '#3d3648'),
    'triton': (318, 149, 94, 22, '#ebd5dd', '#aa909b', '#555266'),
    'ganymede': (304, 150, 108, 13, '#dbbc9b', '#887462', '#4f4650'),
    'charon': (352, 165, 82, 13, '#d4c2b9', '#8a817e', '#444354'),
    'iapetus': (302, 153, 103, -28, '#e7dbc3', '#ab9c88', '#524848'),
    'miranda': (279, 148, 103, 25, '#d7e4d4', '#819b99', '#4a5e6b'),
}


def moon(plate, slug):
    x, y, r, tilt, light, base, dark = MOONS[slug]
    before, after = '', ''
    if slug == 'europa':
        surface = veins(plate, 18, 122, '#8b4d40', '#fff6d9', 23, 1.8)
        surface += group(veins(plate, 10, 120, '#ad6556', '#fff6d9', 16, 1.25), 'rotate(77)')
    elif slug == 'titan':
        haze = plate.radial(((.66, '#eaa055', 0), (.86, '#efac62', .14),
                             (.94, '#ec995c', .48), (1, '#ffbd80', 0)))
        before = disc(x, y, r+15, haze)
        orbit = 'M-194 0a194 41 0 0 1 388 0'
        ring = ''.join(path(orbit, stroke=c, width=w, opacity=a)
                       for c, w, a in (('#f7c1a1', 13, .12), ('#caa696', 2, .23)))
        before = group(ring, 'translate(303 160) rotate(-21)') + before
        surface = veins(plate, 20, 106, '#e3954c', '#ffcc84', 6, 2.4)
        after = oval(x, y, r+4, r+4, stroke='#ffd3a2', width=2, opacity=.48)
    elif slug == 'enceladus':
        surface = craters(plate, 44, 90, light, dark, hi=14, opacity=.34)
        surface += group(veins(plate, 11, 102, '#477c97', '#d7ffff', 15, 1.5), 'translate(-2 49) rotate(-17)')
        plume = ''
        for i in range(9):
            sx = 245+i*7
            d = f'M{sx} {195+i%3*2} Q{sx+12} {239+i%4*9} {sx+97+i*6} {263-i*3}'
            plume += path(d, stroke=ICE, width=3.2 if i%3==0 else 1.2, opacity=.18+i%3*.08)
        before = plate.air(327, 224, 137, 66, ICE, .19) + plume
    elif slug == 'io':
        surface = ''
        for _ in range(56):
            sx, sy = plate.rng.uniform(-114, 114), plate.rng.uniform(-112, 112)
            rx = plate.rng.uniform(3, 24)
            surface += oval(sx, sy, rx, rx*.48, plate.rng.choice(('#e4a057', '#a75737', '#f9e298')), opacity=.45)
        surface += path('M-68 26 Q-61 3 -42 3T-11 15Q7 37-12 51T-56 49Z', '#a8432d')
        surface += path('M-66 23Q-48 8-35 17T-13 26Q-7 38-29 40T-63 33Z', '#58292a')
        surface += path('M-64 20Q-56 12-48 15M-61 35Q-45 44-30 40', stroke='#ffc45c', width=2.7, opacity=.8)
        before = plate.air(281, 67, 68, 52, '#e6a3ca', .18)
        before += path('M271 75Q268 37 244 42Q252 20 281 22Q306 23 319 39Q297 32 290 65Z', '#deb1d6', opacity=.46)
        before += path('M272 66Q278 33 297 30M277 62Q279 43 256 38', stroke='#f6daea', opacity=.59)
    elif slug == 'ceres':
        surface = craters(plate, 100, 100, light, dark, hi=19, opacity=.66)
        surface += oval(-26, -8, 26, 21, '#55545e', light, 1.5, .86)
        surface += path('M-39-5l7-7 7 1 5-2 7 5-6 3-5 3-9-3z M-10 1l4-3 7 1-3 4z M-28 4l4-2 4 3-6 2z', '#fff3dc')
    elif slug == 'triton':
        surface = craters(plate, 88, 105, '#f8e3d8', '#6f6d87', lo=5, hi=10)
        surface += path('M-116 18Q-71-20-37 16T29 27Q67 6 109 28V110H-116Z', '#e8b8bd', opacity=.8)
        surface += group(veins(plate, 8, 101, '#614b61', '#f4e1ee', 13, .9), 'translate(0 51) rotate(-21)')
        for i in range(11):
            sx, sy = plate.rng.uniform(-78, 75), plate.rng.uniform(24, 79)
            surface += path(f'M{sx:.1f} {sy:.1f} q-12 0 -29 13', stroke='#563f5d', width=2.8, opacity=.62)
    elif slug == 'ganymede':
        terrain = 'M-119-73l70 8 37 30 35 2 42 32 60-2v-116h-250z M-112 48l37-17 30 3 29 24 39-2 43 29 44 7v37h-222z'
        surface = path(terrain, '#625953', '#c9af8e', 1.3, .83)
        surface += group(veins(plate, 27, 116, '#6e645c', '#d8c19f', 9, 1), 'rotate(32)')
        surface += craters(plate, 52, 112, light, dark, hi=17)
        surface += oval(-40, -35, 7, 6, '#eee0c2', opacity=.78)
    elif slug == 'charon':
        surface = craters(plate, 50, 88, light, dark, hi=14)
        surface += path('M-86-72q38-28 77-26l39 11 38 30-23 10-14-8-23 4-15-9-24 12-45-7Z', '#854d4d', opacity=.87)
        surface += path('M-97 14l44 6 35-8 30 8 29-16 46-2 M-43 21l30 4 24-4 30-12', stroke='#5b555b', width=4.2, opacity=.8)
        # Pluto is shown only as a much fainter companion, not at its true distance.
        before = group(plate.globe(49, '#cfa58e', '#906958', '#4a344a',
                                  path('M-36-10q17-10 29 6 10-18 24-9 14 13-11 38L-5 28z', '#edc6a9', opacity=.76)),
                       'translate(183 107)')
    elif slug == 'iapetus':
        surface = path('M-117-114H1Q-16-83 3-63T0-19Q-16 5 4 24T25 63L-4 108H-117Z', '#55474b', opacity=.93)
        surface += craters(plate, 68, 105, '#dfcab8', '#352b35', hi=22)
        surface += path('M-112 9l41-12 9 3 13-9 20 1 17-6 25 2 12-4 45 4 46 14',
                        stroke='#eeceb0', width=3.3, opacity=.70)
    else:  # Miranda's coronae and nested fault scarps.
        surface = craters(plate, 39, 110, light, dark, hi=14)
        surface += path('M-86-22l49-51 63-7 51 54-21 52-57 43-40-18z', '#617782', opacity=.79)
        for i in range(8):
            surface += path(f'M{-105+i*10} {21-i*9} L{-5+i*5} {63-i*10} {51+i*5} {21-i*10} {75+i*4} {-25-i*5}',
                            stroke=('#e0e7d6' if i%2 else '#364f5b'), width=3.2, opacity=.68)
    main = plate.globe(r, light, base, dark, surface)
    return (plate.air(x, y, 190, 137, light, .14) + plate.stars(25) + before
            + group(main, f'translate({x} {y}) rotate({tilt})') + after)


ROCKS = {
    'hyperion': ('M-100 0l11-47 33-39 54-12 49 15 39 28 21 34-11 32-4 36-46 40-55 10-49-15-38-38z', '#cbad93', '#725e5a'),
    'phobos': ('M-119 9l15-41 35-32 58-13 66 5 43 32 22 34-18 38-33 27-47 18-61-8-56-22z', '#b9a59c', '#615359'),
    'ryugu': ('M-103 5l42-31 34-27 28-42 35 39 49 27 29 27-43 28-29 28-37 37-33-29-33-23z', '#b2a59b', '#514a53'),
    'bennu': ('M-100 1Q-71-24-37-46L-9-87Q14-74 26-53L89-17 108 4 65 34 22 60-8 89-39 58-70 40Z', '#a19998', '#534957'),
    'vesta': ('M-113 11l14-49 42-37 52-10 61 10 42 37 16 40-12 42-44 33-52 5-54-15-49-22z', '#c1aaa7', '#695b65'),
    'rubble': ('M-93 12l8-50 29-38 62-10 42 11 48 35 10 39-29 50-49 24-67 6-43-29z', '#b2a4a3', '#554957'),
    'comet': ('M-107 5l11-40 33-29 46-12 49 20 27 21 48 12 15 33-22 41-40 17-49-3-20-21-46 3-37-17z', '#b5b9b1', '#514c55'),
    'halley': ('M-121 5l23-36 38-26 52-5 52 11 51 21 21 21-7 34-50 25-58 12-55-11-52-16z', '#aaa39f', '#494451'),
}


def rock(plate, slug):
    contour, light, base = ROCKS[slug]
    fill = plate.linear(((0, light, 1), (.52, base, 1), (1, '#282330', 1)), ' x2="66%" y2="87%"')
    surface = path('M-121-21l62-53 32 32-12 44-59 30z M-40 5l44-54 41-3 66 29-57 15-30 57z',
                   light, opacity=.13)
    if slug == 'hyperion':
        surface += craters(plate, 59, 113, light, '#312733', lo=7, hi=27, opacity=.85)
        for x, y, r in ((-41, -38, 17), (23, -31, 23), (-19, 27, 19), (65, 16, 19), (35, 56, 15)):
            surface += oval(x, y, r, r*.85, '#342938', light, 1.6, .9)
            surface += oval(x-4, y-4, r*.53, r*.48, '#201b26', opacity=.72)
    elif slug == 'phobos':
        surface += group(veins(plate, 18, 142, '#413542', '#d9bcb1', 5, 1.8), 'rotate(19)')
        surface += oval(-57, -21, 36, 27, '#51424b', '#e0c5b0', 2.5, .87)
        surface += path('M-88-14Q-65 7-30-16Q-39 6-66 8Z', '#f8d5bf', opacity=.44)
    else:
        for _ in range(77):
            x, y = plate.rng.uniform(-114, 115), plate.rng.uniform(-83, 83)
            d = plate.rng.uniform(2, 12)
            surface += path(f'M{x:.1f} {y:.1f}l{d*.5:.1f} {-d:.1f} {d:.1f} {d*.6:.1f} {-d*.4:.1f} {d*.6:.1f}z',
                            plate.rng.choice((light, '#302937', base)), opacity=.59)
        if slug in ('bennu', 'ryugu'):
            surface += path('M-109 7l63-9 49 9L46-4l63-1M-8-73l-9 26 4 31-15 25 8 37',
                            stroke=light, width=2.4, opacity=.57)
    return path(contour, fill, light, 1.4, .97) + group(surface, extra=plate.clip(path(contour, '#fff')))


def rock_scene(plate, slug):
    if slug == 'asteroid':
        return (plate.stars(34) + plate.air(280, 158, 216, 118)
                + group(rock(plate, 'rubble'), 'translate(243 145) rotate(-18) scale(.93)')
                + group(rock(plate, 'ryugu'), 'translate(412 186) rotate(12) scale(.46)')
                + group(rock(plate, 'vesta'), 'translate(379 69) rotate(23) scale(.25)'))
    x, y, tilt, scale = {'hyperion': (297, 153, -22, 1.07), 'phobos': (277, 133, -12, .9),
                          'ryugu': (307, 148, 7, 1.09)}[slug]
    terrain = ''
    if slug == 'phobos':
        terrain = group(plate.globe(185, '#c47151', '#663849', '#362637'), 'translate(430 383)')
    return (plate.stars(28) + plate.air(x, y, 192, 126) + terrain
            + group(rock(plate, slug), f'translate({x} {y}) rotate({tilt}) scale({scale})'))


def comet(plate, slug):
    # Dust tail is broad and curved; the ion tail is narrow and straighter.
    dust = plate.linear(((0, '#ffe3bb', .59), (.48, '#e4b0a0', .29), (1, '#b28aaf', 0)))
    ion = plate.linear(((0, '#b9f8fe', .80), (.51, '#7ca7f3', .36), (1, '#a895ef', 0)))
    tails = (path('M-20-2Q72-57 320-49Q196-22 78 20Q15 29-20 11Z', dust)
             + path('M-10 7Q107 8 343 52Q173 42-13 19Z', ion))
    for i in range(14):
        end = plate.rng.uniform(115, 315)
        tails += path(f'M-9 {i-6} Q58 {i*3-33} {end:.1f} {i*3-38}', stroke=dust, width=1.2, opacity=.61)
    coma = plate.air(0, 0, 64, 49, '#d2f7e9', .82)
    head = group(rock(plate, slug), 'scale(.28)' if slug == 'halley' else 'rotate(12) scale(.33)')
    frame = 'translate(171 185) rotate(-22)' if slug == 'halley' else 'translate(184 118) rotate(18)'
    return plate.stars(41) + group(tails + coma + head, frame)


def flare(plate, x, y, r, color, spikes=False):
    halo = plate.air(x, y, r*3.4, r*3.4, color, .40)
    light = plate.radial(((0, '#fffaf7', 1), (.46, PAPER, .94), (1, color, .12)))
    rays = ''
    if spikes:
        rays = path(f'M{x-r*2.3:.1f} {y}h{r*4.6:.1f} M{x} {y-r*2.9:.1f}v{r*5.8:.1f}',
                    stroke=color, width=1.2, opacity=.64)
    return halo + rays + disc(x, y, r, light)


def stellar(plate, slug):
    x, y, r = {'sun': (285, 149, 91), 'betelgeuse': (303, 151, 81),
               'white-dwarfs': (292, 148, 27)}[slug]
    if slug == 'white-dwarfs':
        scene = plate.air(x, y, 164, 115, '#777fcb', .15)
        veil = plate.radial(((0, '#a891d7', .11), (.55, '#a891d7', .05), (1, '#a891d7', 0)))
        for i in range(21):
            a = i*pi/10.5
            rx, ry = plate.rng.uniform(65, 160), plate.rng.uniform(44, 95)
            scene += oval(x+rx*cos(a), y+ry*sin(a), plate.rng.uniform(20, 60), plate.rng.uniform(10, 34),
                          veil, opacity=.82)
        scene += flare(plate, x, y, r, '#a8e0ff', True)
        scene += oval(x, y, r+11, r+11, stroke='#abe0fa', width=1, opacity=.38)
        return plate.stars(39) + scene
    red = slug == 'betelgeuse'
    light, base, dark = ('#ffab85', '#c55246', '#67303d') if red else ('#fff0ae', '#e9893e', '#8d352d')
    body = plate.radial(((0, light, 1), (.56, base, 1), (1, dark, 1)), ' cx="39%" cy="34%" r="68%"')
    disk = disc(0, 0, r, body)
    surface = ''
    for _ in range(95 if red else 145):
        sx, sy = plate.rng.uniform(-r, r), plate.rng.uniform(-r, r)
        rr = plate.rng.uniform(2, 16 if red else 7)
        surface += oval(sx, sy, rr, rr*plate.rng.uniform(.36, .89),
                        plate.rng.choice((light, '#8f393d', '#f7a164')), opacity=plate.rng.uniform(.13, .39))
    ambient = plate.air(x, y, 181, 141, '#ed6b57' if red else '#fcae4b', .25)
    detail = ''
    if red:
        dust = plate.radial(((0, '#302238', .9), (.53, '#613848', .64), (1, '#b16062', 0)))
        detail = (oval(32, 49, 68, 36, dust) + oval(51, 58, 57, 29, dust)
                  + path('M-14 71Q24 44 82 56T161 45Q132 96 57 93Z', dust, opacity=.58))
    else:
        for angle, rise in ((-40, 37), (30, 22), (153, 27), (200, 14)):
            arcs = ''.join(path(f'M{-29+i*3} -80Q{-6+i} {-98-rise+i*1.9:.1f} {20+i} -86',
                                stroke=('#ffc15f' if i%2 else '#e9704f'), width=1.8, opacity=.68)
                           for i in range(6))
            ambient += group(arcs, f'translate({x} {y}) rotate({angle})')
        surface += oval(-25, 31, 9, 4, '#6d3437', '#fcb954', 2, .82)
        surface += oval(-11, 38, 4, 3, '#733733', opacity=.81)
    return (plate.stars(31) + ambient
            + group(disk + group(surface, extra=plate.clip(disc(0, 0, r, '#fff')))
                    + oval(0, 0, r, r, stroke=light, width=1.6, opacity=.66) + detail,
                    f'translate({x} {y})'))


def worlds_in_orbit(plate, slug):
    scene = plate.stars(31)
    if slug == 'trappist':
        # Seven dots, on seven nested orbits; spacing and scale are schematic.
        system = ''
        planets = []
        for i, angle in enumerate((-139, 14, 119, -29, 160, -63, 40)):
            rx = 49+i*24
            ry = 18+i*8
            system += oval(0, 0, rx, ry, stroke=ICE, width=1.2, opacity=.28+i*.028)
            a = angle*pi/180
            planets.append(disc(rx*cos(a), ry*sin(a), 3+i%4, ('#eec4a2', '#9ac9ce', '#dceadd')[i%3]))
        return scene + group(system + flare(plate, 0, 0, 22, '#f48c6d') + ''.join(planets),
                             'translate(299 150) rotate(-24)')
    if slug == 'proxima':
        flare_grad = plate.linear(((0, '#ffb293', .68), (.62, '#ee7f94', .30), (1, '#fca1a6', 0)))
        star = flare(plate, 203, 117, 45, '#ff917e')
        burst = path('M167 88Q225 28 319 58Q241 60 217 99Q277 57 348 81Q260 87 228 122Z', flare_grad)
        orbit = path('M90 176Q306 216 492 139', stroke='#b4c6d7', width=1.3, opacity=.44,
                     extra=' stroke-dasharray="3 7"')
        world = group(plate.globe(47, '#a9bbae', '#5a696d', '#38374b',
                                  craters(plate, 17, 50, '#abc6b9', '#34414c', hi=8)),
                      'translate(387 166)')
        return scene + orbit + star + burst + world
    # A silhouette against a stellar disc, plus an intentionally uncalibrated transit trace.
    star = flare(plate, 263, 117, 74, '#efae82')
    trace = 'M125 227H238Q255 227 264 244Q270 252 289 252H347Q365 252 373 241Q380 227 397 227H476'
    return (scene + star + path('M108 145L472 71', stroke=ICE, width=1.4, opacity=.44,
                                extra=' stroke-dasharray="4 6"')
            + disc(327, 102, 21, '#191a2a') + oval(327, 102, 21, 21, stroke=ICE, width=1.2, opacity=.63)
            + path('M125 227H476', stroke=ICE, opacity=.23) + path(trace, stroke=ICE, width=3.2, opacity=.90)
            + schematic(470, 255))


def schematic(x, y):
    return (f'<text x="{x}" y="{y}" text-anchor="end" font-family="sans-serif" '
            f'font-size="14" fill="{PAPER}" opacity=".65">Схема</text>')


def pleiades(plate):
    members = ((190, 140, 6), (225, 160, 4.5), (259, 94, 7), (289, 151, 9),
               (309, 199, 5), (349, 128, 7.2), (389, 157, 6.6))
    cloud = plate.radial(((0, '#7ba8ff', .34), (.52, '#647bca', .16), (1, '#5363af', 0)))
    scene = plate.stars(51)
    for x, y, _ in members:
        scene += group(oval(12, 2, 68, 26, cloud), f'translate({x} {y}) rotate(-32)')
    for i in range(54):
        x, y, _ = members[i % len(members)]
        x += plate.rng.uniform(-58, 58)
        y += plate.rng.uniform(-35, 35)
        span = plate.rng.uniform(13, 47)
        scene += path(f'M{x:.1f} {y:.1f}q{span*.5:.1f} 1 {span:.1f} {-span*.52:.1f}',
                      stroke='#98baf1', width=plate.rng.uniform(.65, 1.85), opacity=plate.rng.uniform(.10, .31))
    return scene + ''.join(flare(plate, x, y, r, '#a7cbff', True) for x, y, r in members)


def crab(plate):
    cloud = (plate.air(305, 153, 145, 117, '#8c7fe7', .33)
             + plate.air(303, 149, 96, 82, '#7eb8db', .41))
    branches = ''
    for i in range(84):
        a = plate.rng.uniform(0, pi*2)
        reach = plate.rng.uniform(.53, 1)
        p = []
        for t in (.16, .34, .55, .74, 1):
            angle = a + plate.rng.uniform(-.24, .24)
            rr = reach*t*plate.rng.uniform(.91, 1.08)
            p.append((rr*142*cos(angle)+12*sin(i), rr*103*sin(angle)))
        color = ('#ed917e', '#d57598', '#9bc3e6', '#ffb79a')[i%4]
        branches += path(points_path(p), stroke=color, width=plate.rng.uniform(.7, 1.75),
                         opacity=plate.rng.uniform(.26, .73))
        if i % 3 == 0:
            branches += path(points_path((p[2], (p[3][0]+19, p[3][1]-9), (p[4][0]+22, p[4][1]+9))),
                             stroke=color, opacity=.41)
    return (plate.stars(41) + cloud + group(branches, 'translate(304 149) rotate(-22)')
            + flare(plate, 307, 147, 5.6, '#e5eaff', True))


def milky_way(plate):
    # The Milky Way as a horizon-spanning, dust-split band, seen from within its disk.
    band = plate.radial(((0, '#f0c8b7', .36), (.38, '#b893c2', .29), (.72, '#817bc8', .16), (1, '#686bb0', 0)))
    hub = plate.radial(((0, '#ffd8a5', .46), (.41, '#dcb7ad', .27), (1, '#a798cc', 0)))
    scene = oval(0, 0, 318, 62, band) + oval(4, 0, 133, 59, hub) + oval(-96, -15, 185, 44, band)
    for _ in range(280):
        x = plate.rng.uniform(-320, 320)
        y = plate.rng.gauss(0, 15+10*(1-abs(x)/320))
        scene += disc(x, y, plate.rng.uniform(.48, 1.75), plate.rng.choice((PAPER, '#e8bfaf', '#a7adfb')),
                      plate.rng.uniform(.17, .72)*(1-abs(x)/510))
    dust = plate.linear(((0, INK, 0), (.21, INK, .76), (.75, INK, .65), (1, INK, 0)))
    scene += path('M-307-4q78 12 123-6 59-18 107 6 29 13 76-5 65-19 127-1 64 11 181-5l-17 12q-81 21-158 6-72-12-129 9-58 20-92-6-46-11-93-1-66 19-125-9z', dust)
    scene += path('M-156-11q48-26 98-19l45 10q56 3 106-5M-119 15q61 16 129 12l42-6',
                  stroke='#1a1424', width=4.1, opacity=.55)
    return plate.stars(56) + group(scene, 'translate(300 153) rotate(-21)')


def accretion(plate, slug):
    scene = plate.stars(39)
    if slug == 'sagittarius':
        # Face-on, mottled radio ring rather than a generic edge-on accretion disk.
        radiance = plate.radial(((0, '#0f0d17', 1), (.41, '#100d17', 1), (.54, '#702f43', .86),
                                (.63, '#db6d43', .8), (.77, '#e45b4c', .35), (1, '#973d67', 0)))
        center = (308, 149)
        scene += plate.air(*center, 161, 134, '#b75d78', .16)
        scene += disc(*center, 112, radiance)
        for i, (a, b) in enumerate(((15, 106), (143, 208), (238, 318))):
            a, b = a*pi/180, b*pi/180
            x, y = center
            for j in range(5):
                rr = 61+j*2.65
                start = (x+rr*cos(a+j*.055), y+rr*sin(a+j*.055))
                end = (x+rr*cos(b-j*.037), y+rr*sin(b-j*.037))
                scene += path(f'M{start[0]:.1f} {start[1]:.1f} A{rr:.1f} {rr:.1f} 0 0 1 {end[0]:.1f} {end[1]:.1f}',
                              stroke=('#ffc793', '#ffad73', '#efa1a1')[i], width=4.2-(j*.48), opacity=.42-j*.045)
        return scene
    jet = slug == 'quasars'
    x, y = 300, 152
    bloom = plate.air(x, y, 208, 103, '#df938a' if not jet else '#9286ed', .17)
    disk = plate.linear(((0, '#9671bb', .07), (.30, '#d18b9d', .65), (.54, '#fff0c2', .92),
                         (.76, '#ed996a', .70), (1, '#ab6b91', .08)), ' x2="100%" y2="0%"')
    disk_scene = ''
    for i in range(13):
        r = 56+i*8
        disk_scene += oval(0, 0, r, 16+i*1.95, stroke=disk, width=4.7, opacity=.68-i*.03)
    if jet:
        beam = plate.linear(((0, '#947de9', 0), (.44, '#b1b5fd', .42), (.51, '#dfdcff', .86),
                             (.59, '#c4b4ff', .42), (1, '#9378ce', 0)), ' x2="0%" y2="100%"')
        jets = path('M-52-146Q-16-66-6-5Q-17 78-60 150H51Q17 67 7 0Q23-66 53-146Z', beam)
        for i in range(6):
            jets += path(f'M{-26+i*7} -133Q{-12+i*4} -62 {i-3} 0Q{i*3-7} 54 {i*7-14} 139',
                         stroke=beam, width=2.4, opacity=.68)
        return scene + bloom + group(jets + disk_scene, 'translate(300 150) rotate(-28) scale(.91)') + flare(plate, x, 150, 19, '#e7eaff', True)
    silhouette = disc(0, 0, 45, '#100c16') + oval(0, -2, 45, 45, stroke='#bd7794', width=2.4, opacity=.67)
    photon = path('M-46-5A46 53 0 0 1 46-5', stroke='#ffc3a2', width=3, opacity=.72)
    for i in range(9):
        rr = 53+i*11.5
        photon += path(f'M{-rr:.1f} 0a{rr:.1f} {15+i*2.3:.1f} 0 0 0 {rr*2:.1f} 0',
                       stroke=disk, width=3.4, opacity=.79-i*.056)
    return scene + bloom + group(disk_scene + silhouette + photon, 'translate(300 152) rotate(-13)')


def lensing(plate):
    scene = plate.stars(82) + plate.air(300, 148, 183, 113, '#9c93df', .23)
    spindle = plate.radial(((0, '#ffeecc', .90), (.38, '#d5aeba', .47), (1, '#947faf', 0)))
    for _ in range(28):
        x, y = plate.rng.gauss(0, 64), plate.rng.gauss(0, 42)
        r = plate.rng.uniform(4, 15)
        scene += group(oval(0, 0, r*1.72, r*.51, spindle),
                       f'translate({300+x:.1f} {146+y:.1f}) rotate({plate.rng.randint(-70, 70)})')
    for d, color, w in (
        ('M218 110C246 64 317 55 369 87C395 101 403 118 408 133', '#c4d6ff', 4.4),
        ('M245 204C276 224 342 238 383 203C401 185 413 165 414 149', '#b1a9fc', 5.1),
        ('M192 132Q175 177 207 208', '#a8b7fb', 2.5),
        ('M381 69Q410 90 428 120', '#d4bcff', 2.1),
        ('M260 186Q290 207 329 204', '#ebcdde', 2.0),
    ):
        scene += path(d, stroke=color, width=w*3, opacity=.14) + path(d, stroke=color, width=w, opacity=.86)
    return scene


def cosmic_background(plate):
    # Abstract all-sky projection; a monochrome synthetic field, not CMB measurements.
    scene = plate.air(300, 145, 243, 119, '#8776c9', .20)
    field = oval(300, 145, 207, 95, '#2f254a')
    colors = ('#352a4d', '#594675', '#8370a1', '#ab9bc2', '#d9c9e5')
    cells_by_color = {color: [] for color in colors}
    for j in range(18):
        for i in range(38):
            x, y = 91+i*11.4+(j%2)*5.7, 49+j*11.6
            x += plate.rng.uniform(-2.0, 2.0)
            y += plate.rng.uniform(-2.0, 2.0)
            wave = sin(i*.71+j*1.61)*.65 + cos(i*1.68-j*.43)*.72
            c = colors[min(4, max(0, round(2+wave*1.25+plate.rng.uniform(-1, 1))))]
            r = plate.rng.uniform(5.0, 9.5)
            corners = ((x+r*cos(k*pi/3), y+r*sin(k*pi/3)) for k in range(6))
            cells_by_color[c].append(points_path(corners, True))
    cells = ''.join(path(' '.join(corners), color, opacity=.83) for color, corners in cells_by_color.items())
    for d in ('M94 145H506', 'M135 91Q300 114 465 91', 'M135 199Q300 176 465 199',
              'M300 50V240', 'M300 50Q170 145 300 240Q430 145 300 50'):
        cells += path(d, stroke='#efe1fb', width=1, opacity=.24)
    return (scene + field + group(cells, extra=plate.clip(oval(300, 145, 207, 95, '#fff')))
            + oval(300, 145, 207, 95, stroke=LILAC, width=1.85, opacity=.64) + schematic(505, 264))


def ligo(plate):
    grid = path('M100 170H503M100 119H503M100 221H503', stroke=LILAC, width=1, opacity=.17)
    grid += ''.join(path(f'M{x} 105V232', stroke=LILAC, width=1, opacity=.12) for x in range(100, 504, 50))
    samples = []
    for i in range(282):
        t = i/281
        amplitude = 3+63*t**3 if t < .83 else (26+47*.83**3)*max(0, (1-t)/.17)**3
        phase = 5*t+89*t*t*t
        samples.append((100+403*t, 170+amplitude*sin(phase)))
    signal = points_path(samples)
    arms = ('M108 90L199 90L254 51L245 40L192 76H108Z M108 90L73 67L81 56L112 76L139 76'
            'M192 76L199 90 M233 49L241 60')
    return (plate.air(420, 168, 137, 85, LILAC, .18) + grid
            + path(arms, fill='#322a49', stroke='#b2a3dc', width=1.45, opacity=.82)
            + disc(109, 83, 3.2, PAPER) + path(signal, stroke=LILAC, width=6, opacity=.18)
            + path(signal, stroke='#e2dbff', width=2.1) + schematic(507, 252))


def cepheids(plate):
    stars = ''
    for x, y, r in ((139, 117, 19), (216, 91, 31), (301, 83, 42), (390, 91, 31), (465, 117, 19)):
        body = plate.radial(((0, '#fff6d5', .96), (.70, '#edb699', .69), (1, '#a46b88', .21)))
        stars += plate.air(x, y, r*1.8, r*1.8, '#e5a79e', .24) + disc(x, y, r, body)
        stars += oval(x, y, r+5, r+5, stroke='#e1b3c7', opacity=.31)
    curve = 'M112 227C176 227 222 219 248 203S284 171 307 180S337 207 370 219S439 227 488 227'
    return (plate.stars(28) + stars + path('M111 220V234H489M112 199H489', stroke=LILAC, opacity=.24)
            + path(curve, stroke='#f0cff1', width=2.4) + schematic(488, 253))


def pulsars(plate):
    beam = plate.linear(((0, '#9583ed', 0), (.36, '#9cb8fa', .42), (.51, '#ddf1ff', .77),
                         (.69, '#9bb2f9', .30), (1, '#977dd7', 0)), ' x2="0%" y2="100%"')
    jets = path('M-35-150L-5 0L-47 155H41L6 0L37-150Z', beam)
    for step in range(5):
        w = 20+step*13
        jets += path(f'M0-73C{-w} -61 {-w} 61 0 76C{w} 65 {w} -61 0-73Z',
                     stroke='#a2a8f1', width=1.25, opacity=.46-step*.045)
    star = flare(plate, 0, 0, 13, '#b2ddff', True)
    trace = 'M331 214H346l8-6 6 16 8-39 7 37 6-11 8 3H412l8-6 6 16 8-39 7 37 6-11 8 3H481'
    return (plate.stars(31) + group(jets+star, 'translate(252 139) rotate(-49)')
            + path(trace, stroke=LILAC, width=2.1, opacity=.77) + schematic(483, 241))


def space_weather(plate):
    sun = plate.radial(((0, '#ffda88', 1), (.56, '#da8248', .94), (1, '#9b3d41', .67)),
                       ' cx="71%" cy="46%" r="77%"')
    wind = plate.linear(((0, '#ffad7c', .74), (.52, '#bc7c95', .44), (1, '#a4cdf2', 0)))
    scene = plate.stars(22) + plate.air(111, 148, 212, 144, '#fc985f', .22)
    scene += disc(80, 155, 105, sun)
    for i in range(16):
        y = 73+i*10
        scene += path(f'M150 {y} C223 {y-56} 264 {y+22} 426 {y+(i-8)*3}', stroke=wind,
                      width=2.6 if i%3==0 else 1, opacity=.69)
    for i in range(5):
        scene += path(f'M{477+i*13} {63-i*8}C{378-i*10} {83-i*3} {378-i*10} {221+i*3} {479+i*15} {235+i*8}',
                      stroke='#89baff', width=1.4 if i%2 else 2.1, opacity=.53-i*.05)
    earth = plate.globe(31, '#94c8e6', '#447da1', '#2f375c',
                        path('M-24-13l10-7 16 6 3 7-16 4-3 9-6-4zm25 12l16 5 6 6-7 9-3 7-8-4z', '#9ebda0'))
    return scene + group(earth, 'translate(426 148)') + path('M400 135a31 17 0 0 1 49-10', stroke='#b3f6dc', width=2.6, opacity=.78)


def radio(plate):
    # Parabolic dishes share a ground line and point toward a single incidence pattern.
    base = path('M78 244Q223 215 330 234T522 233L522 270H78Z', '#27243b', opacity=.66)
    dishes = ''
    for x, y, s in ((175, 198, .67), (314, 194, 1.02), (419, 210, .56)):
        supports = path('M-15 54l14-42L16 54Z', '#322d4b', '#9a91c3', 1.9, .87)
        bowl = path('M-58-24Q-39 39 48 0Q8 10-58-24Z', '#575077', '#d0c9f5', 2.6)
        bowl += path('M-52-23L5-53L40 0M-27 10L5-53M-14 16L4 1M2 12L16 1', stroke='#bbaddb', width=1.5, opacity=.69)
        dishes += group(supports + group(bowl, 'rotate(-24)'), f'translate({x} {y}) scale({s})')
    signals = ''.join(path(f'M{228-i*16} {70-i*13}q92 {-27+i*2} 181 18', stroke=LILAC,
                           width=1.4, opacity=.20+i*.04) for i in range(5))
    return plate.stars(31) + plate.air(302, 134, 231, 116, LILAC, .17) + signals + base + dishes


def solar(plate, x, y, w, h, cols=6, rows=2):
    panel = plate.linear(((0, '#6d658d', 1), (.45, '#454363', 1), (1, '#282940', 1)),
                         ' x2="35%" y2="100%"')
    frame = f'M{x} {y}h{w}v{h}h{-w}z'
    joints = ''.join(f'M{x+j*w/cols:.1f} {y}v{h}' for j in range(1, cols))
    joints += ''.join(f'M{x} {y+j*h/rows:.1f}h{w}' for j in range(1, rows))
    return path(frame, panel, '#c1abc8', 1.35) + path(joints, stroke='#b6a9c5', opacity=.53)


def dish(x, y, scale=1, turn=0):
    scene = (path('M-42 0Q-35 27 0 30Q33 29 42 0Z', '#8a6d76', '#f2d3c2', 1.65)
             + oval(0, 0, 42, 15, '#e3c3ae', '#ffdfce', 1.65)
             + oval(0, 1, 32, 10, '#b49898', '#f9d3bf', 1, .92)
             + path('M-35 3L0-25L36 3M0-25V4M-22 7Q0 12 23 8', stroke='#765b6b', width=1.5)
             + disc(0, -26, 2.7, '#ffebdd'))
    return group(scene, f'translate({x} {y}) rotate({turn}) scale({scale})')


def truss(d):
    return path(d, stroke='#f1c7ae', width=2.25, opacity=.9)


def solid(plate, d, material='gold'):
    if material == 'silver':
        colors = ('#f3dae0', '#b49ba8', '#564d65')
    elif material == 'dark':
        colors = ('#8b7892', '#4a425a', '#221e32')
    else:
        colors = ('#ffe0b3', '#c58a61', '#633e46')
    fill = plate.linear(((0, colors[0], 1), (.49, colors[1], 1), (1, colors[2], 1)),
                        ' x2="75%" y2="100%"')
    return path(d, fill, colors[0], 1.5)


def spacecraft(plate, slug):
    # Silhouette cues come from the actual craft; contours are art, not technical drawings.
    s = lambda d, material='gold': solid(plate, d, material)
    p = lambda x, y, w, h, cols=6, rows=2: solar(plate, x, y, w, h, cols, rows)
    if slug == 'cassini':
        return (truss('M12-6L108 57M20-6L110 45M71 34l11-13M-31 29l-51 25m2-4-20 32M-12 50v25')
                + s('M-29-28h54l17 43-15 34h-53l-18-23Z')
                + s('M-26-31h51v16h-51ZM-29 45h52l-8 21h-31Z', 'silver')
                + dish(-4, -49, 1.25) + dish(-30, 20, .36, -90)
                + path('M-16-12v39h31v-39zM-1-9v33m12-26v22', stroke='#f3c9ac', opacity=.74)
                + s('M55 23l22 15-15 21-18-13z', 'dark'))
    if slug == 'new-horizons':
        return (s('M-60 24L-27-29l68-5 23 38-30 43-73 1Z')
                + s('M-59 24l71-4 49-16-27 43-72 1z', 'dark') + dish(-2, -33, .94, -12)
                + truss('M39 26l60 12m-60-5 59 13M97 31l26 3-3 16-23-1ZM96 28l-1 26m10-24-1 24m10-23-1 22')
                + s('M-27 5l14-14 13 3v15l-21 5Z', 'silver'))
    if slug == 'dawn':
        return (truss('M-146 1H146M-116 0l-15 10m246-10 15 10')
                + p(-167, -16, 134, 34, 10, 2) + p(33, -16, 134, 34, 10, 2)
                + s('M-28-37h56l10 16V27L17 50H-19L-35 24v-46Z') + dish(6, -37, .59, 9)
                + oval(-10, 41, 12, 6, '#382d49', '#bdccee', 1.3) + oval(15, 41, 9, 5, '#422f49', '#bdccee', 1.3))
    if slug == 'osiris-rex':
        return (truss('M-131-13H116M16 44l20 24 49 1 16 19M36 68l-3 6 49 3')
                + p(-139, -41, 100, 57, 5, 3) + p(39, -41, 100, 57, 5, 3)
                + s('M-39-37h69l14 26V36L12 54l-45-8-15-37Z') + dish(5, -36, .54)
                + s('M-23 2q24-19 48 0l-10 11h-27Z', 'silver') + oval(102, 90, 12, 4, '#d6b7bc'))
    if slug == 'parker':
        return (truss('M-35-25L-35 35h-47m120-58v59h46M-15 35l-49 36M14 35l45 32')
                + p(-94, 32, 53, 23, 4, 1) + p(41, 32, 53, 23, 4, 1)
                + s('M-28-30h55l9 56-16 18h-42L-36 26Z', 'dark')
                + s('M-68-29l14-31 46-12 49 6 27 25-12 29L6 5l-47-5Z', 'silver')
                + path('M-68-33l24 21 49 4 51-18 11-16', stroke='#faf0ec', width=3.5, opacity=.83)
                + path('M-54-48l43-11 38 3 24 16', stroke='#fff0e6', opacity=.72))
    if slug == 'gaia':
        scene = ''
        for i in range(12):
            a = i*pi/6
            scene += truss(f'M{39*cos(a):.1f} {39*sin(a):.1f}L{103*cos(a):.1f} {90*sin(a):.1f}')
        return (s('M-105 0l14-46 37-31 53-12 53 11 39 34 14 45-14 43-39 34-52 11-53-11-38-34Z', 'silver')
                + oval(0, 0, 96, 80, '#4f485f', '#e6bfb3', 1.45) + scene
                + s('M-32-32q32-20 63 0l16 57-18 22h-58l-18-22Z')
                + oval(0, -23, 32, 16, '#7b657b', '#f5d1c2', 1.6) + oval(0, -23, 24, 10, '#393149'))
    if slug == 'rosetta':
        return (truss('M-176-5H169M-6 19v51m25-62 29 31')
                + p(-191, -17, 160, 26, 10, 2) + p(31, -17, 160, 26, 10, 2)
                + s('M-26-40h43l19 25v42L9 42h-38l-11-18v-41Z')
                + dish(24, -31, .62, 44) + s('M-23 6h33v19h-33Z', 'silver'))
    if slug == 'perseverance':
        frame = truss('M-94 46l39-36 47 35 42-7 38-44 22 22M-56 18l13 38m70-38-4 31M-120 8l-21 26-8 37m25-66-14 38 5 21m-16 7 16-7 2 9-9 11Z')
        frame += s('M-76-12l28-22L63-25 89 2 65 25-58 23-28-12z', 'silver')
        frame += truss('M-46-29v-48h11v47m59 6 27-18 17 8m18 38 20 9')
        frame += s('M-59-92l28-8 17 11-4 16-35 1-9-6Z', 'silver')
        frame += disc(-52, -84, 4.8, '#262338') + disc(-38, -84, 4.4, '#2b263b')
        frame += s('M1-24l7-15h38l11 11Z', 'dark')
        for x, y, k in ((-66, 36, .71), (-17, 31, .65), (71, 29, .62), (-91, 51, 1), (-14, 55, .96), (77, 48, .84)):
            wheel = oval(0, 0, 23, 20, '#322b3f', '#c8a9aa', 1.6) + oval(2, 0, 12, 15, '#514558', '#a98aa0', 1.25)
            wheel += path('M-20-9l11 2m-12 5 9 2m-8 5 11 2m-8 4 10 2', stroke='#c2a5a9', opacity=.66)
            frame += group(wheel, f'translate({x} {y}) scale({k})')
        return frame
    if slug == 'kepler':
        return (s('M-48 14L-73-17l26-51 47 8 35 40L15 37Z', 'dark')
                + p(-58, -67, 91, 29, 4, 2)
                + s('M-42-3l85-69 46 28L4 36Q-38 31-42-3Z', 'silver')
                + group(oval(0, 0, 32, 18, '#2c273c', '#e7c8d5', 2.4)
                        + oval(0, 0, 22, 10, '#625376', '#b8a1c2', 1.4), 'translate(66 -59) rotate(34)')
                + truss('M-40 5L3 31M-22 14L59-54M-6 19L75-52'))
    if slug == 'chandra':
        return (p(-127, 25, 83, 23, 6, 2) + p(64, 25, 81, 23, 6, 2) + truss('M-48 35H77')
                + s('M-86-4H83l22 24-18 26H-78L-98 28Z', 'silver')
                + s('M-56-22H73l22 24-15 25H-57l-17-12Z', 'silver')
                + oval(74, 2, 22, 23, '#352c48', '#e5d0dd', 2.5) + oval(76, 2, 14, 15, '#746286', '#c2abc7', 1.6)
                + path('M-58-10H65M-61 3H62M-61 14H57', stroke='#725d7b', width=1.6, opacity=.68))
    if slug == 'juno':
        arms = ''
        for a in (-90, 30, 150):
            arms += group(truss('M40-6H55M40 6H55') + p(52, -14, 104, 28, 9, 2)
                          + p(159, -11, 18, 22, 2, 1), f'rotate({a})')
        return arms + s('M-38-17l17-22h40l18 23v34l-19 19h-35l-21-19Z', 'silver') + dish(0, -8, .70)
    if slug == 'bepi':
        stack = s('M-35-38h70l9 31-12 17H-32L-42-7Z', 'silver')
        stack += s('M-33 11h67l7 35-14 15h-53L-42 46Z') + s('M-29-59h55l12 18H-37Z', 'dark')
        stack += truss('M-168 31H166m-129-46 26-48m-93 26-30-30') + p(-173, 22, 132, 22, 10, 2) + p(41, 22, 132, 22, 10, 2)
        return stack + dish(59, -60, .53, 48) + truss('M-29 26H30m-54 9H29m-61-53h67')
    if slug == 'euclid':
        return (s('M-58-22l64-21 47 17 8 60-49 29-63-13-22-27Z')
                + p(-59, -17, 106, 54, 5, 4) + path('M-64-20L-38-68 36-77l31 67-28 10-75 3Z', '#7f697c', '#f6d3bc', 2)
                + oval(25, -39, 36, 28, '#554661', '#edcfda', 2.3) + oval(32, -40, 25, 18, '#272438', '#a58db1', 1.6)
                + path('M-60-16L-40-61l48-10', stroke='#f5d6bf', width=2))
    if slug == 'voyager-2':
        return (truss('M-2-16L110 47M5-2L99 53M91 43l-14 9M69 30l-13 7M47 17L35 24M-24 10L-88 79m66-56-58 56M32 10l34 15M15 32l17 43')
                + s('M-41-23l28-11 44 7 15 26-12 26-39 13-35-14-8-24Z', 'silver')
                + dish(0, -23, 1.37, -12) + s('M-88 71l-12 8 3 16 17-8-2-15Z', 'dark')
                + truss('M114 48l9 6-6 9-11-9z'))
    if slug == 'tess':
        cameras = ''
        for x, y in ((-19, -36), (13, -36), (-19, -11), (13, -11)):
            cameras += oval(x, y, 12, 10, '#30273e', '#eac7ca', 2) + oval(x, y, 6.5, 5, '#756388', '#c5aacf', 1)
        return (truss('M-112 14H112') + p(-123, -3, 80, 31, 5, 2) + p(43, -3, 80, 31, 5, 2)
                + s('M-41-51h73l16 38v38L21 47h-49l-20-22v-37Z', 'silver')
                + s('M-39-44l59-5 19 33-7 21h-67l-6-24Z', 'dark') + cameras)
    if slug == 'spitzer':
        return (s('M-71-23L-38-55l109 12 20 40-19 43H-45L-78 19Z', 'silver')
                + p(-62, -22, 110, 43, 7, 2)
                + s('M-36-16l79-30 30 13 13 38-27 20-82 20Z', 'silver')
                + group(oval(0, 0, 26, 16, '#30293f', '#ffdfdb', 2.3) + oval(0, 0, 15, 8, '#746b86'),
                        'translate(64 -22) rotate(58)') + truss('M-23 40L84 6'))
    if slug == 'messenger':
        return (truss('M-147 4H150M-12 37v40') + p(-152, -18, 107, 39, 7, 2) + p(45, -18, 107, 39, 7, 2)
                + s('M-39-23h72l18 30-24 39h-55L-51 5Z')
                + s('M-44-25q34-38 84-17l16 28-25 12-76-12Z', 'silver')
                + path('M-42-23Q-8-44 49-27', stroke='#fff3e7', width=2.3))
    if slug == 'dart':
        return (truss('M-167 4H168M-2 20v24') + p(-174, -8, 137, 25, 10, 2) + p(37, -8, 137, 25, 10, 2)
                + s('M-35-28h65l12 17v38H-34l-11-9v-31Z')
                + oval(15, -20, 23, 8, '#e9be99', '#ffe5ce', 1.65)
                + s('M-27-19h17v14h-17Z', 'dark'))
    raise KeyError(slug)


# Subject position and camera angle are chosen to match the scene, not archive order.
MISSION_FRAMES = {
    'cassini': (284, 146, -25, 1.26), 'new-horizons': (249, 135, 9, 1.11),
    'dawn': (307, 126, -13, 1.03), 'osiris-rex': (259, 126, -12, .99),
    'parker': (337, 145, -29, 1.30), 'gaia': (296, 155, -18, 1.12),
    'rosetta': (289, 131, -12, .91), 'perseverance': (308, 170, -4, 1.28),
    'kepler': (282, 161, 10, 1.48), 'chandra': (309, 150, -23, 1.26),
    'juno': (301, 155, -9, .82), 'bepi': (293, 149, 12, .96),
    'euclid': (300, 155, -21, 1.29), 'voyager-2': (319, 134, 18, 1.25),
    'tess': (299, 152, -13, 1.21), 'spitzer': (308, 155, 19, 1.43),
    'messenger': (299, 125, -16, 1.05), 'dart': (256, 145, -14, .85),
}


def ringed_saturn(plate):
    rings_back = ''
    rings_front = ''
    for i in range(19):
        if i in (9, 10):
            continue
        rx = 120+i*3.7
        ry = rx*.23
        for back in (True, False):
            arc = path(f'M{-rx:.1f} 0A{rx:.1f} {ry:.1f} 0 0 {int(back)} {rx:.1f} 0',
                       stroke=('#f3c49e' if i%3 else '#cca3a8'), width=2.7, opacity=.33 if back else .41)
            if back:
                rings_back += arc
            else:
                rings_front += arc
    surface = veins(plate, 25, 125, '#885b66', '#e1b39f', 3, 2)
    planet = plate.globe(98, '#dcac94', '#a47678', '#65526b', surface)
    return group(rings_back + planet + rings_front, 'translate(407 177) rotate(-21) scale(.77)')


def mission_scene(plate, slug):
    x, y, tilt, scale = MISSION_FRAMES[slug]
    scene = plate.stars(29) + plate.air(x, y, 212, 136, alpha=.16)
    if slug == 'cassini':
        scene += ringed_saturn(plate)
    elif slug == 'new-horizons':
        tiny = group(plate.globe(56, '#d5b0a9', '#9d6f70', '#61485b',
                                 path('M-24-8q9-13 23 0 11-8 20 1l-4 20-17 14-15-10z', '#eed3c3', opacity=.79)),
                     'translate(431 191) rotate(-14)')
        scene += path('M348 182Q391 185 484 169', stroke=GOLD, width=1.2, opacity=.37,
                      extra=' stroke-dasharray="4 6"') + tiny
    elif slug == 'dawn':
        scene += group(rock(plate, 'vesta'), 'translate(187 220) scale(.30)', extra=' opacity=".72"')
        dwarf = plate.globe(47, '#c6b4aa', '#82757c', '#48404d',
                            craters(plate, 25, 49, '#c6b4aa', '#48404d', hi=11)
                            + oval(-17, -7, 4, 3, '#e9d8c5'))
        scene += group(dwarf, 'translate(407 212)', extra=' opacity=".71"')
    elif slug == 'osiris-rex':
        scene += group(rock(plate, 'bennu'), 'translate(405 225) rotate(-10) scale(.57)', extra=' opacity=".76"')
    elif slug == 'parker':
        photosphere = plate.radial(((0, '#ffe4a4', .95), (.62, '#e79561', .69), (1, '#b65257', .18)),
                                   ' cx="65%" cy="30%" r="74%"')
        scene += plate.air(113, 184, 239, 144, '#ee985d', .27) + disc(6, 243, 218, photosphere)
        for i in range(7):
            scene += path(f'M{86+i*16} {65+i*16}Q{170+i*7} {19+i*16} {191+i*10} {98+i*15}',
                          stroke='#ffc383', width=2.5, opacity=.36)
    elif slug == 'gaia':
        scene += plate.stars(70)
        scene += path('M109 198Q276 31 495 91M126 219Q297 56 494 105', stroke='#c6a6d9', width=1.4, opacity=.37)
        for px, py in ((163, 151), (416, 74), (443, 99), (174, 179), (374, 228)):
            scene += flare(plate, px, py, 3.9, '#c5ccff', True)
    elif slug == 'rosetta':
        scene += group(rock(plate, 'comet'), 'translate(393 208) rotate(17) scale(.69)', extra=' opacity=".69"')
        scene += path('M365 191Q383 114 431 112M373 193Q397 149 439 140', stroke=ICE, width=1.5, opacity=.37)
    elif slug == 'perseverance':
        scene += path('M30 231l93-17 62-22 82 10 42-13 62 13 40-18 66 23 94-9V278H30Z', '#673d4b', opacity=.57)
        scene += path('M53 248l122-16 65 3 72-10 111 16 91-13M102 258l96-14 82 4 56-6 91 10 77-8',
                      stroke='#dd896c', width=2.25, opacity=.49)
        for _ in range(23):
            px, py = plate.rng.randrange(126, 484), plate.rng.randrange(233, 271)
            scene += oval(px, py, plate.rng.uniform(2, 8), plate.rng.uniform(1, 3), '#9c6768', opacity=.59)
    elif slug == 'kepler':
        scene += flare(plate, 439, 92, 30, '#d0b6dc') + disc(446, 97, 8, '#2b253e')
        scene += path('M366 101l110-23M369 110l110-22', stroke='#c0a4dc', opacity=.28)
    elif slug == 'chandra':
        scene += plate.air(201, 119, 114, 77, '#a875d2', .27)
        for i in range(10):
            scene += path(f'M{103+i*9} {138-i*7}q{28+i*6} -47 {70+i*8} -24', stroke='#bc8edb', opacity=.20)
    elif slug == 'juno':
        normal = ('#b78072', '#edc6a4', '#714e65')
        surface = veins(plate, 27, 139, normal[0], normal[1], 7, 3.1)
        surface += oval(-88, -15, 42, 14, '#a65154', '#db9b82', 1.2, .7)
        scene += group(plate.globe(129, normal[1], normal[0], normal[2], surface), 'translate(430 278) rotate(-12)',
                       extra=' opacity=".69"')
    elif slug in ('bepi', 'messenger'):
        surface = craters(plate, 57, 123, '#c8a899', '#564957', hi=23, opacity=.64)
        frame = 'translate(129 228)' if slug == 'bepi' else 'translate(441 208)'
        scene += group(plate.globe(96, '#a38c86', '#79636a', '#5b4a60', surface), frame, extra=' opacity=".76"')
    elif slug == 'euclid':
        glow = plate.radial(((0, '#e7c4c3', .66), (.45, '#b591bd', .34), (1, '#8f76a6', 0)))
        for _ in range(29):
            px, py = plate.rng.randrange(115, 502), plate.rng.randrange(65, 246)
            sx = plate.rng.uniform(3, 12)
            scene += group(oval(0, 0, sx, sx*.38, glow), f'translate({px} {py}) rotate({plate.rng.randrange(-55, 55)})')
    elif slug == 'voyager-2':
        surface = veins(plate, 17, 114, '#435f9c', '#a7c2f4', 4, 2.4)
        scene += group(plate.globe(98, '#98bcfa', '#5479be', '#3a3c75', surface), 'translate(161 153) rotate(-12)',
                       extra=' opacity=".82"')
    elif slug == 'tess':
        scene += path('M138 81l96 6v65m150-56 83-8m-42 5 17 92-68 12', stroke='#b6b1e2', width=1.6, opacity=.34)
        scene += ''.join(flare(plate, px, py, 3.2, '#c7c4ff', True)
                         for px, py in ((138, 81), (234, 87), (467, 88), (442, 185), (374, 197)))
    elif slug == 'spitzer':
        cloud = plate.radial(((0, '#ca776f', .34), (.39, '#bf7b99', .16), (1, '#9a70b0', 0)))
        for i in range(11):
            scene += group(oval(0, 0, 75, 24, cloud), f'translate({127+i*32} {157+51*sin(i*.52):.1f}) rotate(-24)')
    elif slug == 'dart':
        target = group(rock(plate, 'rubble'), 'translate(470 131) rotate(13) scale(.44)', extra=' opacity=".76"')
        target += group(rock(plate, 'rubble'), 'translate(413 150) rotate(-19) scale(.23)')
        scene += target + path('M371 143l21 7-15 9', stroke='#ffc8a5', width=2.0, opacity=.62)
    return scene + group(spacecraft(plate, slug), f'translate({x} {y}) rotate({tilt}) scale({scale})')


def launch(plate):
    scene = plate.stars(25) + plate.air(285, 208, 166, 111, '#f4a46f', .22)
    exhaust = plate.linear(((0, '#ffe0a4', .96), (.47, '#e99678', .64), (1, '#ad657d', 0)),
                           ' x2="0%" y2="100%"')
    plume = path('M-13 53H13Q13 74 41 138H-44Q-17 90-13 53Z', exhaust)
    plume += path('M-4 46h9L9 116H-9Z', exhaust)
    body = (solid(plate, 'M-16-47Q-12-76 0-91Q14-74 16-45V47L5 62H-7L-16 48Z', 'silver')
            + solid(plate, 'M-29-22l10 12V49l-10 8-9-8V-8Z M29-22l9 13v58l-9 8-10-8v-59Z', 'silver')
            + path('M-16 7h32M-16 21h32M-16-38h32', stroke='#7c5873', width=2.5))
    for i in range(11):
        scene += oval(142+i*29, 238+7*sin(i), 41, 19, exhaust, opacity=.20)
    guide = path('M329 228Q337 110 452 53', stroke=GOLD, opacity=.32, extra=' stroke-dasharray="4 7"')
    return scene + guide + group(plume + body, 'translate(300 133) rotate(15)')


def space_telescopes(plate):
    # Open segmented mirror, enclosed visible-light tube, and a long X-ray barrel.
    mirror = ''
    for q in range(-2, 3):
        for r in range(-2, 3):
            if max(abs(q), abs(r), abs(q+r)) > 2 or q == r == 0:
                continue
            x, y = 22.5*q, 26*(r+q*.5)
            pts = ((x+14.2*cos(i*pi/3), y+14.2*sin(i*pi/3)) for i in range(6))
            mirror += path(points_path(pts, True), ('#bc8269', '#f1c291', '#e3ab7f')[(q-r)%3], '#f8d5ab', 1.2)
    shield = solid(plate, 'M-91 58L7 34 91 57 36 89-40 85Z', 'silver')
    layers = path('M-87 65L-36 93 38 96 83 65M-83 72L-33 101 40 104 81 71', stroke='#c9abc4', width=1.65, opacity=.72)
    webb = group(shield + layers + mirror + truss('M0 62V-35L-27 42M0-35L25 45'), 'translate(306 135) scale(1.11)')
    other = group(spacecraft(plate, 'chandra'), 'translate(160 103) rotate(-20) scale(.46)', extra=' opacity=".83"')
    hubble = (solar(plate, -84, -12, 48, 27, 4, 2) + solar(plate, 38, -12, 49, 27, 4, 2)
              + solid(plate, 'M-38-56H35V53L19 66H-25L-38 52Z', 'silver')
              + oval(-3, -56, 36, 14, '#4b3e56', '#f0cddd', 1.9)
              + truss('M-38-29H35M-38 36H35M-37 49H35') + dish(28, 39, .30, 56))
    other += group(hubble, 'translate(465 121) rotate(28) scale(.57)', extra=' opacity=".83"')
    return plate.stars(35) + plate.air(289, 153, 213, 130) + other + webb


def space_debris(plate):
    scene = plate.stars(24) + plate.air(252, 174, 195, 118, '#9ab9ed', .20)
    arcs = ''.join(group(oval(0, 0, 183+i*14, 48+i*7, stroke=GOLD, width=1.15, opacity=.29),
                         f'translate(296 151) rotate({-26+i*18})') for i in range(4))
    earth = plate.globe(74, '#9bcdf0', '#457a9e', '#333b67',
                        path('M-68-18l23-24 13 7 21-2 14 11-18 10-7 17-17-2 13 13 8 4 8 11-11 19-5 15-8 1-1-23-13-21-9-13Zm50-37l17-9 13 8-8 13-10 3zm60 31l9-6 17 8 12 13-7 11-13-9-12 3-8-10z', '#9aab8e', opacity=.83))
    scene += arcs + group(earth, 'translate(295 155)')
    parts = ('M-9-7L6-8 11 3-2 10-11 3Z', 'M-8-12L5-12 8 11-5 13Z', 'M-9-3L3-10 10-4 0 9Z')
    for i in range(32):
        a = plate.rng.uniform(0, pi*2)
        scale = plate.rng.uniform(.22, .88)
        x = 299 + (147+i%4*21)*cos(a)
        y = 152 + (63+i%5*8)*sin(a)
        scene += group(path(parts[i%3], '#967786', GOLD, 1.25, .86),
                       f'translate({x:.1f} {y:.1f}) rotate({i*37%180}) scale({scale:.2f})')
    return scene


# Dispatch has no shelf fallback: every new article needs an intentional subject plate.
SUBJECTS = {
    **dict.fromkeys(MOONS, moon),
    **dict.fromkeys(('asteroid', 'hyperion', 'phobos', 'ryugu'), rock_scene),
    **dict.fromkeys(('comet', 'halley'), comet),
    **dict.fromkeys(('sun', 'betelgeuse', 'white-dwarfs'), stellar),
    **dict.fromkeys(('trappist', 'proxima', 'exoplanet'), worlds_in_orbit),
    **dict.fromkeys(('sagittarius', 'black-hole', 'quasars'), accretion),
    **dict.fromkeys(MISSION_FRAMES, mission_scene),
}

OBSERVATIONS = {
    'pleiades': pleiades, 'crab': crab, 'milky-way': milky_way, 'lensing': lensing,
    'cosmic-background': cosmic_background, 'ligo': ligo, 'cepheids': cepheids,
    'pulsars': pulsars, 'space-weather': space_weather, 'radio': radio,
    'launch': launch, 'space-telescopes': space_telescopes, 'space-debris': space_debris,
}


def illustration(slug, accent, title):
    """Return an independent SVG document for one library slug."""
    plate = Plate(slug, accent, title)
    scene = OBSERVATIONS[slug](plate) if slug in OBSERVATIONS else SUBJECTS[slug](plate, slug)
    return plate.render(scene)
