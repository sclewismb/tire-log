"""Builds the car side views for Tire Log from outlines traced over real side-on photos.

Coordinates are in the traced photo's frame (Pilot: Wikimedia Commons photo
"Honda Pilot 3.5 Elite AWD 2024 (54210182186).jpg"; G80: "Genesis G80 3.3 HTRAC DH FL
Vik Black (5).jpg", mirrored so both cars face left). Only the shapes were traced;
no photo pixels are used. Run:  python tools/car_art.py  -> prints the JS for index.html.
"""
import json, math

WHITE = '#ffffff'; EDGE = '#9aa5b1'; SHADE = '#e9edf1'; GLASS = '#26303b'; TRIM = '#2f363f'
TIRE = '#1c2026'; RIM = '#cfd6de'; SPOKE = '#7d8794'; RED = '#b3262d'; LAMP = '#56616d'


def wheel(cx, cy, r, spokes=10):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TIRE}"/>'
    rr = r * 0.74
    s += f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="{RIM}"/>'
    for i in range(spokes):
        a = i * 2 * math.pi / spokes
        s += (f'<line x1="{cx + rr*0.28*math.cos(a):.1f}" y1="{cy + rr*0.28*math.sin(a):.1f}" '
              f'x2="{cx + rr*0.93*math.cos(a+0.12):.1f}" y2="{cy + rr*0.93*math.sin(a+0.12):.1f}" '
              f'stroke="{SPOKE}" stroke-width="{r*0.07:.1f}" stroke-linecap="round"/>')
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.16:.1f}" fill="{SPOKE}"/>'
    return s


def svg(viewbox, label, parts, gid):
    # White paint with a soft shadow toward the sills, like a white car in daylight.
    defs = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#ffffff"/>'
            f'<stop offset="1" stop-color="#dde3e9"/></linearGradient></defs>')
    return f'<svg viewBox="{viewbox}" role="img" aria-label="{label}">' + defs + ''.join(parts) + '</svg>'


# ---------------- 2023 Honda Pilot (traced, front at left) ----------------
P_BODY = ("M22,336 L18,300 L22,262 L30,228 L48,213 L120,203 L190,192 L232,178 L275,150 L318,120 L340,110 "
          "L420,106 L540,104 L612,108 L650,113 L716,126 L720,136 L740,168 L752,186 L764,206 L766,240 L768,290 "
          "L770,320 L760,334 L625,336 A79,79 0 0 0 467,336 L197,336 A73,73 0 0 0 51,336 Z")
pilot = svg('8 96 772 306', 'White 2023 Honda Pilot, side view', [
    '<ellipse cx="395" cy="388" rx="380" ry="9" fill="rgba(0,0,0,.14)"/>',
    f'<path d="{P_BODY}" fill="url(#pilotBody)" stroke="{EDGE}" stroke-width="2.2" stroke-linejoin="round"/>',
    # roof rail
    f'<path d="M338,108 L612,104" stroke="{TRIM}" stroke-width="5" stroke-linecap="round"/>',
    # side glass (front, rear door, quarter) and blacked-out B pillar
    f'<path d="M240,199 L298,146 Q330,128 368,127 L626,124 Q640,128 640,150 L636,160 L578,186 L506,190 L346,196 Z" fill="{GLASS}"/>',
    f'<path d="M507,125 L523,125 L519,189 L503,190 Z" fill="{WHITE}"/>',
    # tailgate glass / D pillar
    f'<path d="M652,121 L713,128 L747,186 L737,190 L668,146 Z" fill="{GLASS}"/>',
    # mirror
    f'<path d="M200,193 L206,182 L238,180 L241,201 L212,206 Z" fill="{TRIM}"/>',
    # door shut lines and handles
    f'<path d="M190,205 L192,328 M345,198 L346,330 M520,192 L512,300" stroke="{EDGE}" stroke-width="1.6" fill="none"/>',
    f'<rect x="298" y="219" width="40" height="8" rx="4" fill="{EDGE}"/><rect x="455" y="212" width="40" height="8" rx="4" fill="{EDGE}"/>',
    # black lower cladding, arch flares, bumpers
    f'<path d="M197,318 L467,318 L467,336 L197,336 Z" fill="{TRIM}"/>',
    f'<path d="M51,336 A73,73 0 0 1 197,336" fill="none" stroke="{TRIM}" stroke-width="11"/>',
    f'<path d="M467,336 A79,79 0 0 1 625,336" fill="none" stroke="{TRIM}" stroke-width="11"/>',
    f'<path d="M618,292 L769,288 L770,320 L760,334 L625,336 Z" fill="{TRIM}"/>',
    f'<path d="M18,302 L52,312 L51,336 L22,336 Z" fill="{TRIM}"/>',
    # lights
    f'<path d="M30,228 L62,217 L72,223 L40,241 Z" fill="{LAMP}"/>',
    f'<path d="M655,199 L732,196 L761,207 L763,223 L690,226 L658,215 Z" fill="{RED}"/>',
    wheel(124, 323, 58), wheel(547, 325, 58),
], 'pilotBody')

# ---------------- 2019 Genesis G80 (traced, mirrored to face left) ----------------
# Traced on a true side-on photo of the same DH body: Wikimedia Commons
# "Hyundai Genesis G330 DH Platinum Silver (9).jpg", mirrored so it faces left.
# Its wheelbase spans 427 px = 3010 mm, so it is scaled to the Pilot's 2890 mm = 423 units.
G_S = (3010/427) / (2890/423)
G_BODY = ("M62,462 L60,425 L64,408 L74,393 L150,378 L240,366 L300,351 L345,326 L392,313 L430,311 L480,311 "
          "L525,313 L548,317 L580,326 L606,340 L626,352 L662,357 L700,361 L713,364 L721,376 L725,396 L726,422 "
          "L725,450 L718,468 L700,473 L633,474 A50,50 0 0 0 535,474 L210,472 A54,54 0 0 0 103,470 L68,470 Z")
g80 = svg('8 96 772 306', 'White 2019 Genesis G80, side view', [
    '<ellipse cx="392" cy="388" rx="366" ry="9" fill="rgba(0,0,0,.14)"/>',
    f'<g transform="translate({22-60*G_S:.2f},{382-509*G_S:.2f}) scale({G_S:.4f})">',
    f'<path d="{G_BODY}" fill="url(#g80Body)" stroke="{EDGE}" stroke-width="2.1" stroke-linejoin="round"/>',
    # chrome window surround, then the glass
    f'<path d="M313,362 L350,326 Q358,318 398,316 L540,316 Q556,317 572,326 L604,347 L597,352 L420,357 Z" fill="{RIM}"/>',
    f'<path d="M319,359 L352,329 Q360,321 399,319 L539,319 Q554,320 569,328 L597,346 L420,354 Z" fill="{GLASS}"/>',
    f'<path d="M414,319 L424,319 L423,355 L414,356 Z" fill="{TRIM}"/><path d="M538,319 L544,319 L548,350 L542,350 Z" fill="{RIM}"/>',
    # mirror
    f'<path d="M292,361 L298,350 L325,348 L330,365 L301,368 Z" fill="{WHITE}" stroke="{EDGE}" stroke-width="1.6"/>',
    # shoulder crease, door shut lines, handles, chrome sill strip
    f'<path d="M150,388 L700,372" stroke="#e3e8ed" stroke-width="2" fill="none"/>',
    f'<path d="M252,372 L256,470 M418,358 L418,471 M548,352 L540,418" stroke="{EDGE}" stroke-width="1.5" fill="none"/>',
    f'<rect x="372" y="376" width="32" height="6" rx="3" fill="{EDGE}"/><rect x="528" y="374" width="32" height="6" rx="3" fill="{EDGE}"/>',
    f'<path d="M232,462 L520,462" stroke="{RIM}" stroke-width="4" stroke-linecap="round"/>',
    # lights
    f'<path d="M66,404 L128,392 L136,398 L76,413 Z" fill="{LAMP}"/>',
    f'<path d="M648,373 L708,370 L713,383 L668,386 L650,381 Z" fill="{RED}"/>',
    wheel(157, 462, 47, 12), wheel(584, 463, 47, 12),
    '</g>',
], 'g80Body')

if __name__ == '__main__':
    print(json.dumps({'pilot': pilot, 'g80': g80}))
