#!/usr/bin/env python3
"""Compose /workspace/qa-wild1/grid-wild1.png from Blender shots + reference silhouettes.

Output: /workspace/qa-wild1/grid-wild4.png

Reference silhouettes are constructed from the canonical measurement sheet
(species-spec.json). They are not traced from photographs.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageOps

REPO = Path('/workspace/bp-wild')
SPEC = json.loads((REPO / 'wildlife' / 'species-spec.json').read_text())
META = json.loads((REPO / 'wildlife' / 'glb' / 'metadata.json').read_text())
SHOTS = Path('/workspace/qa-wild1/shots')
OUT = Path('/workspace/qa-wild1/grid-wild4.png')

BG = (194, 204, 189)
PAPER = (236, 232, 220)
INK = (32, 28, 24)
INK2 = (70, 62, 52)
ACCENT = (90, 72, 42)
SIL_MODEL = (42, 40, 38)
SIL_REF = (160, 42, 36)
RULE = (180, 172, 158)

ORDER = ['bald_eagle', 'common_loon', 'black_capped_chickadee', 'sockeye_salmon', 'moose']


def font(size, bold=False):
    candidates = [
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def crop_subject(im, pad=18, bg=BG, tol=18):
    px = im.convert('RGB')
    w, h = px.size
    xs, ys = [], []
    data = px.getdata()
    for y in range(h):
        row = y * w
        for x in range(w):
            r, g, b = data[row + x]
            if abs(r - bg[0]) > tol or abs(g - bg[1]) > tol or abs(b - bg[2]) > tol:
                xs.append(x)
                ys.append(y)
    if not xs:
        return im
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad + 1)
    y1 = min(h, y1 + pad + 1)
    return im.crop((x0, y0, x1, y1))


def model_silhouette(im, size, bg=BG, tol=18):
    """Make a tight silhouette of the model, fitted into size (w,h) with padding."""
    crop = crop_subject(im, pad=4, bg=bg, tol=tol)
    rgb = crop.convert('RGB')
    w, h = rgb.size
    mask = Image.new('L', (w, h), 0)
    md = mask.load()
    d = rgb.load()
    for y in range(h):
        for x in range(w):
            r, g, b = d[x, y]
            if abs(r - bg[0]) > tol or abs(g - bg[1]) > tol or abs(b - bg[2]) > tol:
                md[x, y] = 255
    # fit into size
    tw, th = size
    scale = min((tw - 16) / w, (th - 16) / h)
    nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
    mask = mask.resize((nw, nh), Image.Resampling.NEAREST)
    out = Image.new('L', (tw, th), 0)
    out.paste(mask, ((tw - nw) // 2, (th - nh) // 2))
    return out, scale


# ---------- reference silhouettes (metres, +x anterior / to the right, +y up) ----------

def _ellipse(draw, cx, cy, rx, ry, scale, origin, fill=255):
    ox, oy = origin
    x0 = ox + (cx - rx) * scale
    x1 = ox + (cx + rx) * scale
    y0 = oy - (cy + ry) * scale
    y1 = oy - (cy - ry) * scale
    draw.ellipse([x0, y0, x1, y1], fill=fill)


def _poly(draw, pts, scale, origin, fill=255):
    ox, oy = origin
    xy = [(ox + x * scale, oy - y * scale) for x, y in pts]
    draw.polygon(xy, fill=fill)


def _rect(draw, cx, cy, w, h, scale, origin, fill=255):
    _poly(draw, [
        (cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
        (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2),
    ], scale, origin, fill)


def draw_ref(spec_id, size):
    """Side-view reference silhouette from the sheet, facing right. Returns L image."""
    sp = SPEC['species'][spec_id]
    p = sp['parts']
    tw, th = size
    img = Image.new('L', (tw, th), 0)
    dr = ImageDraw.Draw(img)

    # Choose a scale so the animal's canonical length fills ~78% of the width.
    if spec_id == 'moose':
        length = sp['noseToRump']
        height = sp['shoulderHeight'] * 1.25  # antlers
    elif spec_id == 'sockeye_salmon':
        length = sp['length']
        height = sp['bodyDepth'] * 1.35
    else:
        length = sp['length']
        height = sp.get('heightPerched') or sp.get('heightSwim') or length * 0.4
        if spec_id == 'bald_eagle':
            height = 0.72
        elif spec_id == 'common_loon':
            height = 0.32
        elif spec_id == 'black_capped_chickadee':
            height = 0.08
    scale = min((tw - 24) / length, (th - 24) / height)
    # origin: put the animal centred
    # we'll place the geometric mid-length at the canvas centre, ground near the bottom
    if spec_id == 'moose':
        origin = (tw / 2 - 0 * scale, th - 12)
        draw_moose(dr, sp, p, scale, origin)
    elif spec_id == 'sockeye_salmon':
        origin = (tw / 2, th / 2 + 4)
        draw_sockeye(dr, sp, p, scale, origin)
    elif spec_id == 'common_loon':
        origin = (tw / 2, th / 2 + 10)
        draw_loon(dr, sp, p, scale, origin)
    elif spec_id == 'bald_eagle':
        origin = (tw / 2, th - 12)
        draw_eagle(dr, sp, p, scale, origin)
    else:
        origin = (tw / 2, th - 12)
        draw_chickadee(dr, sp, p, scale, origin)
    return img



def draw_eagle(d, sp, p, s, o):
    """Perched adult, fairly upright, wings folded as a shield, primaries over the tail."""
    L = sp['length']
    # feet at y=0, mid-length near x=0. Body axis ~55 deg from horizontal.
    # Classic perched-raptor outline, constructed from the sheet lengths.
    body = [
        (0.08, 0.22), (0.16, 0.40), (0.14, 0.55), (0.02, 0.58),
        (-0.12, 0.48), (-0.18, 0.32), (-0.10, 0.18), (0.02, 0.16),
    ]
    _poly(d, body, s, o)
    # folded wing shield + primaries reaching over the tail
    _poly(d, [(0.10, 0.48), (0.04, 0.60), (-0.14, 0.54), (-0.28, 0.34),
              (-0.22, 0.26), (-0.04, 0.42)], s, o)
    # tail, pointing down and back
    _poly(d, [(-0.14, 0.32), (-L/2 + 0.08, 0.16), (-L/2, 0.08), (-0.10, 0.20)], s, o)
    # short thick neck and white head
    _poly(d, [(0.10, 0.54), (0.20, 0.64), (0.22, 0.54), (0.12, 0.48)], s, o)
    _ellipse(d, 0.26, 0.64, 0.070, 0.055, s, o)
    # heavy hooked yellow bill (silhouette)
    _poly(d, [(0.32, 0.66), (L/2 - 0.02, 0.60), (L/2, 0.56),
              (L/2 - 0.04, 0.48), (0.34, 0.56)], s, o)
    # tarsus + foot
    _poly(d, [(0.02, 0.18), (0.08, 0.18), (0.09, 0.04), (0.03, 0.04)], s, o)
    _poly(d, [(0.00, 0.04), (0.15, 0.03), (0.15, 0.00), (-0.02, 0.00), (-0.03, 0.03)], s, o)


def draw_loon(d, sp, p, s, o):
    """Swimming adult, wings tucked, dagger bill, legs far back."""
    L = sp['length']
    # body on the waterline, mid-length at x=0
    _ellipse(d, -0.04, 0.03, p['body'] * 0.52, p['bodyDepth'] * 0.50, s, o)
    # tucked wing on the flank
    _ellipse(d, -0.02, 0.07, 0.16, 0.035, s, o)
    # thick neck rising slightly, short
    _poly(d, [(0.14, 0.06), (0.26, 0.13), (0.28, 0.07), (0.16, 0.00)], s, o)
    # head + long straight dagger bill
    _ellipse(d, 0.30, 0.12, p['head'] * 0.52, 0.040, s, o)
    _poly(d, [(0.34, 0.136), (L/2, 0.122), (L/2, 0.108), (0.34, 0.100)], s, o)
    # short tail
    _poly(d, [(-0.26, 0.06), (-L/2, 0.04), (-L/2, 0.02), (-0.26, 0.02)], s, o)
    # legs trailing at the stern, webbed
    _poly(d, [(-0.26, -0.02), (-0.22, -0.02), (-0.30, -0.15), (-0.34, -0.15)], s, o)
    _poly(d, [(-0.38, -0.15), (-0.22, -0.15), (-0.30, -0.20)], s, o)


def draw_chickadee(d, sp, p, s, o):
    """Perched, one smooth silhouette: big head on a plump body, tiny bill, long tail."""
    L = sp['length']
    # Place from the sheet: bill tip at +L/2, tail tip at -L/2.
    x_bill = L / 2
    x_head = x_bill - p['bill'] - p['head'] * 0.48
    x_body = x_head - p['head'] * 0.35 - p['body'] * 0.28
    x_tail = -L / 2
    # plump body and large overlapping head — one silhouette, almost no neck
    _ellipse(d, x_body, 0.036, p['body'] * 0.55, p['bodyDepth'] * 0.55, s, o)
    _ellipse(d, x_head, 0.048, p['head'] * 0.55, 0.015, s, o)
    # tiny bill
    _poly(d, [(x_head + p['head'] * 0.35, 0.050), (x_bill, 0.049),
              (x_bill, 0.046), (x_head + p['head'] * 0.35, 0.046)], s, o)
    # long narrow tail
    _poly(d, [(x_body - p['body'] * 0.35, 0.040), (x_tail, 0.038),
              (x_tail, 0.034), (x_body - p['body'] * 0.35, 0.032)], s, o)
    # folded wing along the flank
    _ellipse(d, x_body - 0.002, 0.042, p['body'] * 0.40, 0.008, s, o)
    # short legs under the body
    _poly(d, [(x_body - 0.002, 0.018), (x_body + 0.003, 0.018),
              (x_body + 0.003, 0.003), (x_body - 0.002, 0.003)], s, o)
    _poly(d, [(x_body - 0.004, 0.004), (x_body + 0.010, 0.003),
              (x_body + 0.010, 0.000), (x_body - 0.004, 0.000)], s, o)


def draw_sockeye(d, sp, p, s, o):
    """Spawning male: red body, green head, hump, hooked kype, modest fins."""
    L = sp['length']
    depth = p['humpHeight']
    # continuous body that rises into the hump
    body_pts = []
    import math
    for i in range(20):
        a = math.pi * i / 19  # 0..pi along length, upper then we'll do lower
        pass
    # upper profile: snout -> head -> hump -> back -> peduncle
    upper = [
        (L/2, 0.00),
        (L/2 - 0.03, 0.03),
        (L/2 - p['head'], 0.05),
        (0.12, depth * 0.55),
        (0.00, depth * 0.38),
        (-0.16, depth * 0.16),
        (-L/2 + 0.10, depth * 0.08),
        (-L/2 + 0.08, 0.00),
    ]
    lower = [
        (-L/2 + 0.08, 0.00),
        (-L/2 + 0.10, -depth * 0.12),
        (-0.10, -depth * 0.30),
        (0.10, -depth * 0.28),
        (L/2 - p['head'], -depth * 0.18),
        (L/2 - 0.04, -0.04),
        (L/2, -0.01),
    ]
    _poly(d, upper + lower[1:], s, o)
    # hooked kype (lower jaw turns up)
    _poly(d, [(L/2 - 0.05, -0.02), (L/2 + 0.02, -0.035), (L/2 - 0.02, -0.05),
              (L/2 - 0.07, -0.03)], s, o)
    # modest forked caudal
    _poly(d, [(-L/2 + 0.10, 0.02), (-L/2, depth * 0.28),
              (-L/2 + 0.05, 0.00), (-L/2, -depth * 0.28),
              (-L/2 + 0.10, -0.02)], s, o)
    # modest dorsal on the hump
    _poly(d, [(0.10, depth * 0.50), (0.05, depth * 0.50 + 0.06), (0.00, depth * 0.36)], s, o)
    # tiny adipose
    _poly(d, [(-0.16, depth * 0.14), (-0.18, depth * 0.18), (-0.20, depth * 0.12)], s, o)
    # modest anal
    _poly(d, [(-0.14, -depth * 0.16), (-0.18, -depth * 0.22), (-0.20, -depth * 0.10)], s, o)


def draw_moose(d, sp, p, s, o):
    """Standing Alaska bull: long muzzle, shoulder hump, dewlap, palmate antlers, long legs."""
    L = sp['noseToRump']
    H = sp['shoulderHeight']
    belly = p['bellyClearance']
    # barrel + chest as one outline
    # rump
    _ellipse(d, -0.35, (H + belly) / 2 - 0.05, 0.70, p['chestDepth'] * 0.40, s, o)
    # chest / shoulder, slightly higher
    _ellipse(d, 0.25, (H + belly) / 2 + 0.05, 0.55, p['chestDepth'] * 0.45, s, o)
    # shoulder hump ridge
    _ellipse(d, 0.30, H - 0.10, 0.32, 0.18, s, o)
    # thick short neck
    _poly(d, [(0.45, H - 0.30), (0.85, H - 0.48), (0.80, H - 0.70), (0.40, H - 0.55)], s, o)
    # skull
    _ellipse(d, 0.90, H - 0.55, 0.22, 0.18, s, o)
    # long overhanging muzzle
    _ellipse(d, L/2 - 0.18, H - 0.62, p['snout'] * 0.55, 0.13, s, o)
    _ellipse(d, L/2 - 0.04, H - 0.66, 0.10, 0.07, s, o)
    # dewlap / bell hanging from the throat
    _poly(d, [(0.78, H - 0.70), (0.86, H - 0.70),
              (0.84, H - 0.70 - p['bell']), (0.76, H - 0.70 - p['bell'] - 0.04),
              (0.72, H - 0.70 - p['bell'] * 0.5)], s, o)
    # ear
    _poly(d, [(0.78, H - 0.40), (0.74, H - 0.40 + p['ear'] * 0.75), (0.68, H - 0.38)], s, o)
    # palmate antler, near side
    palm_x, palm_y = 0.62, H + 0.20
    _poly(d, [
        (0.55, H - 0.28), (0.62, H - 0.05),
        (palm_x - 0.06, palm_y - 0.12),
        (palm_x + 0.14, palm_y + 0.02),
        (palm_x + 0.10, palm_y + 0.22),
        (palm_x - 0.08, palm_y + 0.16),
        (0.52, H - 0.10),
    ], s, o)
    for dx, dy in ((0.12, 0.28), (0.04, 0.34), (-0.06, 0.28), (-0.12, 0.18)):
        _poly(d, [(palm_x + dx * 0.3, palm_y + dy * 0.25),
                  (palm_x + dx, palm_y + dy),
                  (palm_x + dx - 0.04, palm_y + dy * 0.25)], s, o)
    # long legs with a slight joint, hooves on y=0
    for x, knee in ((-0.65, 0.70), (0.28, 0.68)):
        _poly(d, [(x - 0.07, belly + 0.04), (x + 0.08, belly + 0.04),
                  (x + 0.05, knee), (x - 0.05, knee)], s, o)
        _poly(d, [(x - 0.045, knee), (x + 0.05, knee),
                  (x + 0.04, 0.16), (x - 0.04, 0.16)], s, o)
        _poly(d, [(x - 0.05, 0.16), (x + 0.05, 0.16),
                  (x + 0.06, 0.00), (x - 0.07, 0.00)], s, o)



def sil_rgb(mask, color, outline=None):
    w, h = mask.size
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = im.load()
    m = mask.load()
    for y in range(h):
        for x in range(w):
            if m[x, y] > 80:
                px[x, y] = (*color, 255)
    if outline:
        edge = mask.filter(ImageFilter.FIND_EDGES)
        e = edge.load()
        for y in range(h):
            for x in range(w):
                if e[x, y] > 40:
                    px[x, y] = (*outline, 255)
    return im


# Characteristic size (metres) used only to choose a shared crop window for
# a species' game-distance pair, so 15 m and 60 m stay in proportion.
CHAR_SIZE = {
    'bald_eagle': 2.20,
    'common_loon': 0.80,
    'black_capped_chickadee': 0.135,
    'sockeye_salmon': 0.61,
    'moose': 2.74,
}


def crop_game_frame(im, sid, near_dist, fov_deg=70, target_frac=0.22, min_frac=0.22):
    """Center-crop with a window sized from the nearer distance of this species.

    Both distances of a species use the same crop so relative size stays honest.
    The window is chosen so the nearer animal occupies roughly target_frac of
    the cropped frame (enough to read in the poster) while keeping landscape.
    """
    w, h = im.size
    char = CHAR_SIZE[sid]
    ang = math.degrees(2 * math.atan((char * 0.5) / max(near_dist, 0.01)))
    frac = ang / fov_deg
    crop_frac = min(1.0, max(min_frac, frac / target_frac))
    cw, ch = max(1, int(w * crop_frac)), max(1, int(h * crop_frac))
    x0 = (w - cw) // 2
    y0 = (h - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch))


def fit(im, box, bg=PAPER):
    tw, th = box
    canvas = Image.new('RGB', (tw, th), bg)
    im = im.convert('RGB')
    w, h = im.size
    scale = min(tw / w, th / h)
    nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(im, ((tw - nw) // 2, (th - nh) // 2))
    return canvas


def measure_line(sp, meta):
    acc = meta.get('accuracy') or {}
    lines = []
    if 'length' in sp:
        m = acc.get('lengthY')
        lines.append(f"Length {sp['length']*100:.0f} cm" + (f"  (model {m['measured']*100:.0f} cm)" if m else ''))
    if 'wingspan' in sp:
        m = acc.get('wingspanX')
        lines.append(f"Wingspan {sp['wingspan']*100:.0f} cm" + (f"  (model {m['measured']*100:.0f} cm)" if m else ''))
    if 'shoulderHeight' in sp:
        lines.append(f"Shoulder {sp['shoulderHeight']:.2f} m")
        lines.append(f"Nose–rump {sp['noseToRump']:.2f} m  (model {acc.get('noseToRumpY',{}).get('measured',0):.2f} m)")
        lines.append(f"Antler spread {sp['antlerSpread']*100:.0f} cm")
    if 'bodyDepth' in sp and sp['id'] == 'sockeye_salmon':
        flag = ' (est.)' if sp.get('bodyDepthEstimated') else ''
        lines.append(f"Hump depth {sp['bodyDepth']*100:.0f} cm{flag}")
    if 'weightKg' in sp:
        w = sp['weightKg']
        lines.append(f"Mass {w*1000:.0f} g" if w < 1 else f"Mass {w:.1f} kg")
    if 'wingbeatHz' in sp:
        lines.append(f"Wingbeat {sp['wingbeatHz']:g} Hz")
    if 'tailBeatHz' in sp:
        lines.append(f"Tail-beat {sp['tailBeatHz']:g} Hz")
    lines.append(f"Tris {meta['triCount']}   mid {meta.get('lodMidTriCount', '?')}   far {meta.get('lodTriCount', '?')}")
    return lines



def _target_length(sp):
    return sp.get('noseToRump') or sp['length']


def _ppm(sp, sil_w, sil_h):
    length = _target_length(sp)
    if sp['id'] == 'moose':
        height = sp['shoulderHeight'] * 1.3
    elif sp['id'] == 'sockeye_salmon':
        height = sp['bodyDepth'] * 1.5
    elif sp['id'] == 'bald_eagle':
        height = 0.80
    elif sp['id'] == 'common_loon':
        height = 0.40
    else:
        height = 0.10
    return min((sil_w - 36) / length, (sil_h - 36) / height)


def sil_panel_ref(sid, size):
    sp = SPEC['species'][sid]
    tw, th = size
    img = Image.new('L', (tw, th), 0)
    dr = ImageDraw.Draw(img)
    ppm = _ppm(sp, tw, th)
    # origin: mid-length at centre x; ground or mid-line as in the model crop
    if sid in ('common_loon', 'sockeye_salmon'):
        origin = (tw / 2, th / 2)
    else:
        origin = (tw / 2, th - 18)
    if sid == 'moose':
        draw_moose(dr, sp, sp['parts'], ppm, origin)
    elif sid == 'sockeye_salmon':
        draw_sockeye(dr, sp, sp['parts'], ppm, origin)
    elif sid == 'common_loon':
        draw_loon(dr, sp, sp['parts'], ppm, origin)
    elif sid == 'bald_eagle':
        draw_eagle(dr, sp, sp['parts'], ppm, origin)
    else:
        draw_chickadee(dr, sp, sp['parts'], ppm, origin)
    if img.getextrema()[1] == 0:
        raise RuntimeError(f'reference silhouette for {sid} is empty (mask never painted)')
    panel = Image.new('RGB', (tw, th), (228, 224, 212))
    panel.paste(Image.new('RGB', (tw, th), SIL_REF), (0, 0), img)
    return panel


def sil_panel_model(sid, side_im, meta, size):
    """Place the model side silhouette on the same ppm scale as the reference."""
    sp = SPEC['species'][sid]
    tw, th = size
    crop = crop_subject(side_im, pad=2)
    rgb = crop.convert('RGB')
    w, h = rgb.size
    mask = Image.new('L', (w, h), 0)
    md, d = mask.load(), rgb.load()
    bg, tol = BG, 18
    for y in range(h):
        for x in range(w):
            r, g, b = d[x, y]
            if abs(r - bg[0]) > tol or abs(g - bg[1]) > tol or abs(b - bg[2]) > tol:
                md[x, y] = 255
    # side view: image X is world Y (length), image Y is world Z (height)
    meas_L = meta['measuredLengthY']
    ppm = _ppm(sp, tw, th)
    nw = max(1, int(round(meas_L * ppm)))
    nh = max(1, int(round(h * (nw / w))))
    mask = mask.resize((nw, nh), Image.Resampling.NEAREST)
    panel = Image.new('L', (tw, th), 0)
    if sid in ('common_loon', 'sockeye_salmon'):
        ox, oy = (tw - nw) // 2, (th - nh) // 2
    else:
        ox, oy = (tw - nw) // 2, th - 18 - nh
    panel.paste(mask, (ox, oy))
    out = Image.new('RGB', (tw, th), (228, 224, 212))
    out.paste(Image.new('RGB', (tw, th), SIL_MODEL), (0, 0), panel)
    return out




def _view_label(sid, col):
    if sid in ('bald_eagle', 'black_capped_chickadee'):
        return {
            'tq': '¾ view (flight)',
            'side': 'Side (perched)',
            'aux': 'Top (flight)',
        }[col]
    if sid == 'common_loon':
        return {
            'tq': '¾ view (swimming)',
            'side': 'Side (swimming)',
            'aux': 'Top (flight)',
        }[col]
    if sid == 'moose':
        return {'tq': '¾ view', 'side': 'Side', 'aux': 'Front (antlers)'}[col]
    return {'tq': '¾ view', 'side': 'Side', 'aux': 'Top (plan)'}[col]


def main():
    # poster: 5-column layout plus a before/after strip
    W, H = 4200, 4080
    poster = Image.new('RGB', (W, H), PAPER)
    dr = ImageDraw.Draw(poster)
    Ftitle = font(54, True)
    Fsub = font(22, False)
    Fname = font(32, True)
    Fsci = font(20, False)
    Fbody = font(18, False)
    Fsmall = font(15, False)
    Flabel = font(16, True)

    dr.rectangle([0, 0, W, 140], fill=(52, 48, 42))
    dr.text((60, 22), 'Bush Pilot VR  —  Wildlife test batch 1  (organic pipeline, pass 4)',
            font=Ftitle, fill=(236, 232, 220))
    dr.text((60, 90),
            'Low-poly, flat-colour 3D  ·  real-world size  ·  scripted in Blender 5.3.0  ·  '
            'reference silhouettes are drawn from the measurement sheet, not from photographs  ·  '
            'QA poses: perched / swimming / flight',
            font=Fsub, fill=(200, 192, 178))

    row_h = 530
    top = 160
    margin = 50
    cols = [520, 820, 820, 1100, 720]

    for i, sid in enumerate(ORDER):
        sp = SPEC['species'][sid]
        meta = META['species'][sid]
        y = top + i * row_h
        x = margin
        dr.line([margin, y - 10, W - margin, y - 10], fill=RULE, width=2)

        cw = cols[0] - 20
        dr.text((x, y + 8), sp['common'], font=Fname, fill=INK)
        dr.text((x, y + 48), sp['scientific'], font=Fsci, fill=INK2)
        dr.text((x, y + 78), f"Body type  {sp['bodyType']}    {sp['form']}", font=Fsmall, fill=INK2)
        ty = y + 115
        for line in measure_line(sp, meta):
            dr.text((x, ty), line, font=Fbody, fill=INK)
            ty += 26
        ty += 8
        for wrap in _wrap(sp['habitat'], 42)[:3]:
            dr.text((x, ty), wrap, font=Fsmall, fill=INK2)
            ty += 20
        x += cols[0]

        im = Image.open(SHOTS / f'{sid}_threequarter.png')
        poster.paste(fit(crop_subject(im), (cols[1] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), _view_label(sid, 'tq'), font=Flabel, fill=ACCENT)
        x += cols[1]

        side = Image.open(SHOTS / f'{sid}_side.png')
        poster.paste(fit(crop_subject(side), (cols[2] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), _view_label(sid, 'side'), font=Flabel, fill=ACCENT)
        x += cols[2]

        sil_w, sil_h = (cols[3] - 24) // 2, row_h - 58
        m_panel = sil_panel_model(sid, side, meta, (sil_w, sil_h))
        r_panel = sil_panel_ref(sid, (sil_w, sil_h))
        poster.paste(m_panel, (x + 8, y + 32))
        poster.paste(r_panel, (x + 8 + sil_w + 8, y + 32))
        dr.text((x + 8, y + 4), 'Model silhouette', font=Flabel, fill=SIL_MODEL)
        dr.text((x + 8 + sil_w + 8, y + 4), 'Reference (from the sheet)', font=Flabel, fill=SIL_REF)
        x += cols[3]

        view = 'front' if sid == 'moose' else 'top'
        im = Image.open(SHOTS / f'{sid}_{view}.png')
        poster.paste(fit(crop_subject(im), (cols[4] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), _view_label(sid, 'aux'), font=Flabel, fill=ACCENT)

    # game-distance strip: perspective, game-like sun + hemisphere, 70° FOV.
    # Each species uses one shared crop window sized from its nearer distance,
    # so 15 m vs 60 m (or 50 m vs 200 m) stay in honest proportion.
    ba_top = top + len(ORDER) * row_h + 16
    ba_h = 500
    dr.rectangle([0, ba_top, W, ba_top + ba_h], fill=(228, 224, 212))
    dr.text((60, ba_top + 8),
            'Game distance  —  perspective, 70° horizontal FOV, game-like sun (0xfff1dc) + hemisphere fill.  '
            'Birds at 15 m and 60 m; moose at 50 m and 200 m; sockeye just under the water at 5 m.  '
            'Each pair shares one crop window (sized from the nearer shot) so scale stays honest.  '
            'A chickadee at 15 m is already a speck, as it will be in the headset.',
            font=Flabel, fill=ACCENT)
    DISTS = {
        'bald_eagle': (15, 60),
        'common_loon': (15, 60),
        'black_capped_chickadee': (15, 60),
        'sockeye_salmon': (5,),
        'moose': (50, 200),
    }
    cell_w = (W - 2 * margin) // len(ORDER)
    thumb_h = ba_h - 78
    for i, sid in enumerate(ORDER):
        cx = margin + i * cell_w
        sp = SPEC['species'][sid]
        dr.text((cx + 4, ba_top + 32), sp['common'], font=Fsmall, fill=INK)
        dists = DISTS[sid]
        pair_w = (cell_w - 24) // max(2, len(dists)) if len(dists) > 1 else cell_w - 24
        if len(dists) == 1:
            pair_w = cell_w - 24
        near = dists[0]
        for j, d in enumerate(dists):
            path = SHOTS / f'{sid}_dist_{d}.png'
            x = cx + 4 + j * (pair_w + 8)
            if path.exists():
                im = crop_game_frame(Image.open(path), sid, near)
                poster.paste(fit(im, (pair_w, thumb_h - 16)), (x, ba_top + 52))
            label = f'{d} m' + ('  (under water)' if sid == 'sockeye_salmon' else '')
            dr.text((x, ba_top + ba_h - 24), label, font=Fsmall, fill=INK2)

    # binocular row: 8x magnification at typical spotting distance
    bn_top = ba_top + ba_h + 12
    bn_h = 520
    dr.rectangle([0, bn_top, W, bn_top + bn_h], fill=(220, 226, 230))
    dr.text((60, bn_top + 8),
            'Binocular view  —  typical spotting distance through roughly 8× (FOV 70°/8 = 8.75°), game-like lighting.  '
            'Chickadee at 30 m, loon at 80 m, eagle at 150 m, moose at 400 m, sockeye 8 m from the bank.  '
            'This is how field marks should read when Neil raises the glasses.',
            font=Flabel, fill=ACCENT)
    BINOC_LABEL = {
        'bald_eagle': '150 m  ·  8×',
        'common_loon': '80 m  ·  8×',
        'black_capped_chickadee': '30 m  ·  8×',
        'sockeye_salmon': '8 m from the bank  ·  8×',
        'moose': '400 m  ·  8×',
    }
    cell_w = (W - 2 * margin) // len(ORDER)
    thumb_h = bn_h - 70
    for i, sid in enumerate(ORDER):
        cx = margin + i * cell_w
        sp = SPEC['species'][sid]
        dr.text((cx + 4, bn_top + 32), sp['common'], font=Fsmall, fill=INK)
        path = SHOTS / f'{sid}_binoc.png'
        if path.exists():
            im = Image.open(path)
            poster.paste(fit(im, (cell_w - 16, thumb_h - 12)), (cx + 4, bn_top + 52))
        dr.text((cx + 4, bn_top + bn_h - 22), BINOC_LABEL[sid], font=Fsmall, fill=INK2)

    fy = H - 80
    dr.rectangle([0, fy, W, H], fill=(52, 48, 42))
    foot = ('Sources for the sheet: USFWS, NPS (Kenai Fjords, Glacier, Isle Royale, Harpers Ferry, Glacier Bay), '
            'Alaska Department of Fish and Game, plus Cornell Lab / Audubon measurements as cited in wildlife/notes/species. '
            'No copyrighted photographs were used or committed.   Blender ' + META.get('blender', '5.3.0'))
    dr.text((60, fy + 28), foot, font=Fsmall, fill=(200, 192, 178))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    poster.save(OUT, 'PNG')
    print('WROTE', OUT, poster.size)



def _wrap(text, width):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


if __name__ == '__main__':
    main()
