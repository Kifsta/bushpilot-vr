#!/usr/bin/env python3
"""Compose /workspace/qa-wild1/grid-wild1.png from Blender shots + reference silhouettes.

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
OUT = Path('/workspace/qa-wild1/grid-wild1.png')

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

def _ellipse(draw, cx, cy, rx, ry, scale, origin, fill=0):
    ox, oy = origin
    x0 = ox + (cx - rx) * scale
    x1 = ox + (cx + rx) * scale
    y0 = oy - (cy + ry) * scale
    y1 = oy - (cy - ry) * scale
    draw.ellipse([x0, y0, x1, y1], fill=fill)


def _poly(draw, pts, scale, origin, fill=0):
    ox, oy = origin
    xy = [(ox + x * scale, oy - y * scale) for x, y in pts]
    draw.polygon(xy, fill=fill)


def _rect(draw, cx, cy, w, h, scale, origin, fill=0):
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
    L = sp['length']
    # perched side view, feet on y=0, body horizontal, wings folded against the back
    # stations from the sheet, mid-length at x=0
    x_tail = -L / 2
    x_bill = L / 2
    x_body = 0.0  # mid
    # body
    _ellipse(d, -0.02, 0.40, p['body'] * 0.50, p['bodyDepth'] * 0.50, s, o)
    # neck
    _poly(d, [(-0.02 + p['body'] * 0.35, 0.42), (0.22, 0.50), (0.22, 0.38),
              (-0.02 + p['body'] * 0.30, 0.30)], s, o)
    # head
    _ellipse(d, 0.30, 0.50, p['head'] * 0.52, p['headDepth'] * 0.50, s, o)
    # bill + hook
    _poly(d, [(0.36, 0.52), (x_bill, 0.50), (x_bill - 0.01, 0.46),
              (x_bill - 0.02, 0.44), (0.38, 0.46)], s, o)
    # T-pose wing, seen edge-on as a bar through the shoulder (matches the model rest pose)
    _ellipse(d, 0.04, 0.50, 0.30, 0.045, s, o)
    # tail
    _poly(d, [(-0.18, 0.42), (x_tail, 0.40), (x_tail, 0.34), (-0.18, 0.32)], s, o)
    # leg + foot
    _poly(d, [(-0.04, 0.28), (0.00, 0.28), (0.00, 0.04), (-0.04, 0.04)], s, o)
    _poly(d, [(-0.02, 0.04), (0.05, 0.03), (0.05, 0.00), (-0.04, 0.00), (-0.06, 0.03)], s, o)


def draw_loon(d, sp, p, s, o):
    L = sp['length']
    # swimming, waterline at y=0, mid-length at x=0
    _ellipse(d, -0.02, 0.02, p['body'] * 0.52, p['bodyDepth'] * 0.50, s, o)
    # neck
    _poly(d, [(0.16, 0.06), (0.28, 0.14), (0.28, 0.06), (0.18, 0.00)], s, o)
    # head
    _ellipse(d, 0.32, 0.12, p['head'] * 0.52, 0.042, s, o)
    # dagger bill
    _poly(d, [(0.36, 0.14), (L / 2, 0.12), (0.36, 0.10)], s, o)
    # T-pose wing, edge-on
    _ellipse(d, 0.00, 0.08, 0.22, 0.03, s, o)
    # leg far back, trailing
    _poly(d, [(-0.28, -0.04), (-0.24, -0.04), (-0.30, -0.16), (-0.34, -0.16)], s, o)
    _poly(d, [(-0.36, -0.16), (-0.24, -0.16), (-0.30, -0.22)], s, o)


def draw_chickadee(d, sp, p, s, o):
    L = sp['length']
    # perched, large head, long tail, short neck
    _ellipse(d, -0.005, 0.040, p['body'] * 0.55, p['bodyDepth'] * 0.50, s, o)
    _ellipse(d, 0.028, 0.050, p['head'] * 0.55, 0.012, s, o)
    _poly(d, [(0.040, 0.050), (L / 2, 0.049), (0.040, 0.046)], s, o)  # bill
    _poly(d, [(-0.028, 0.044), (-L / 2, 0.042), (-L / 2, 0.038), (-0.028, 0.034)], s, o)
    _ellipse(d, 0.000, 0.048, 0.030, 0.006, s, o)  # T-pose wing, edge-on
    _poly(d, [(-0.006, 0.024), (-0.002, 0.024), (-0.002, 0.004), (-0.006, 0.004)], s, o)
    _poly(d, [(-0.008, 0.006), (0.006, 0.004), (0.006, 0.000), (-0.008, 0.000)], s, o)


def draw_sockeye(d, sp, p, s, o):
    L = sp['length']
    depth = p['humpHeight']
    # mid-body at origin, snout +x
    _ellipse(d, -0.02, 0.00, p['body'] * 0.52, depth * 0.42, s, o)
    # hump
    _ellipse(d, 0.10, depth * 0.22, 0.10, depth * 0.28, s, o)
    # head
    _ellipse(d, L / 2 - p['head'] * 0.5, 0.00, p['head'] * 0.52, depth * 0.30, s, o)
    # kype
    _poly(d, [(L / 2 - 0.04, -0.01), (L / 2 + 0.01, -0.03), (L / 2 - 0.03, -0.04)], s, o)
    # peduncle + forked caudal
    _ellipse(d, -L / 2 + 0.12, 0.00, 0.10, depth * 0.16, s, o)
    _poly(d, [(-L / 2 + 0.10, 0.00), (-L / 2, p['caudalSpan'] * 0.45),
              (-L / 2 + 0.05, 0.00), (-L / 2, -p['caudalSpan'] * 0.45)], s, o)
    # dorsal
    _poly(d, [(0.12, depth * 0.40), (0.06, depth * 0.40 + 0.09), (0.00, depth * 0.36)], s, o)
    # adipose
    _poly(d, [(-0.18, depth * 0.14), (-0.20, depth * 0.16), (-0.22, depth * 0.12)], s, o)
    # anal
    _poly(d, [(-0.16, -depth * 0.16), (-0.20, -depth * 0.22), (-0.22, -depth * 0.10)], s, o)


def draw_moose(d, sp, p, s, o):
    L = sp['noseToRump']
    H = sp['shoulderHeight']
    # feet at y=0, mid-length at x=0, head to the right
    # barrel
    _ellipse(d, -0.15, (H + p['bellyClearance']) / 2, p['body'] * 0.38, p['chestDepth'] * 0.42, s, o)
    # chest / hump
    _ellipse(d, 0.35, H - 0.40, 0.50, 0.50, s, o)
    _ellipse(d, 0.40, H - 0.12, 0.32, 0.16, s, o)
    # neck
    _poly(d, [(0.55, H - 0.35), (0.85, H - 0.45), (0.80, H - 0.62), (0.50, H - 0.55)], s, o)
    # head + snout
    _ellipse(d, 0.95, H - 0.50, 0.22, 0.16, s, o)
    _ellipse(d, L / 2 - 0.15, H - 0.55, p['snout'] * 0.50, 0.13, s, o)
    # bell
    _poly(d, [(0.80, H - 0.62), (0.84, H - 0.62 - p['bell']), (0.76, H - 0.62 - p['bell'])], s, o)
    # ear
    _poly(d, [(0.80, H - 0.38), (0.78, H - 0.38 + p['ear'] * 0.7), (0.72, H - 0.38)], s, o)
    # antler (near side), palmate
    palm_x, palm_y = 0.70, H + 0.15
    _poly(d, [
        (0.62, H - 0.30), (palm_x - 0.04, palm_y - 0.15), (palm_x + 0.10, palm_y + 0.05),
        (palm_x + 0.02, palm_y + 0.25), (palm_x - 0.10, palm_y + 0.10), (0.58, H - 0.20),
    ], s, o)
    # tines
    for dx, dy in ((0.06, 0.28), (0.00, 0.32), (-0.08, 0.26)):
        _poly(d, [(palm_x + dx * 0.4, palm_y + dy * 0.3),
                  (palm_x + dx, palm_y + dy),
                  (palm_x + dx - 0.03, palm_y + dy * 0.3)], s, o)
    # legs
    for x in (-0.70, 0.35):
        _poly(d, [(x - 0.05, p['bellyClearance'] + 0.05), (x + 0.05, p['bellyClearance'] + 0.05),
                  (x + 0.04, 0.16), (x - 0.04, 0.16)], s, o)
        _poly(d, [(x - 0.04, 0.16), (x + 0.04, 0.16), (x + 0.05, 0.00), (x - 0.06, 0.00)], s, o)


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
    lines.append(f"Tris {meta['triCount']}   LOD {meta.get('lodTriCount', '?')}")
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



def main():
    # poster: 4200 x 3000
    W, H = 4200, 3100
    poster = Image.new('RGB', (W, H), PAPER)
    dr = ImageDraw.Draw(poster)
    Ftitle = font(54, True)
    Fsub = font(22, False)
    Fname = font(32, True)
    Fsci = font(20, False)
    Fbody = font(18, False)
    Fsmall = font(15, False)
    Flabel = font(16, True)

    dr.rectangle([0, 0, W, 150], fill=(52, 48, 42))
    dr.text((60, 28), 'Bush Pilot VR  —  Wildlife test batch 1', font=Ftitle, fill=(236, 232, 220))
    dr.text((60, 98),
            'Low-poly, flat-colour 3D  ·  real-world size  ·  scripted in Blender 5.3.0  ·  '
            'reference silhouettes are drawn from the measurement sheet, not from photographs',
            font=Fsub, fill=(200, 192, 178))

    row_h = 560
    top = 180
    margin = 50
    # columns: info 520, 3/4 820, side 820, sil pair 1100, top/front 720
    cols = [520, 820, 820, 1100, 720]
    labels = ['', '¾ view', 'Side', 'Model silhouette  |  reference silhouette (from the sheet)', 'Top / front']

    for i, sid in enumerate(ORDER):
        sp = SPEC['species'][sid]
        meta = META['species'][sid]
        y = top + i * row_h
        x = margin
        # row rule
        dr.line([margin, y - 10, W - margin, y - 10], fill=RULE, width=2)

        # info
        cw = cols[0] - 20
        dr.text((x, y + 8), sp['common'], font=Fname, fill=INK)
        dr.text((x, y + 48), sp['scientific'], font=Fsci, fill=INK2)
        dr.text((x, y + 78), f"Body type  {sp['bodyType']}    {sp['form']}", font=Fsmall, fill=INK2)
        ty = y + 115
        for line in measure_line(sp, meta):
            dr.text((x, ty), line, font=Fbody, fill=INK)
            ty += 26
        # field marks, first sentence of habitat
        ty += 8
        for wrap in _wrap(sp['habitat'], 42)[:3]:
            dr.text((x, ty), wrap, font=Fsmall, fill=INK2)
            ty += 20
        x += cols[0]

        # 3/4
        im = Image.open(SHOTS / f'{sid}_threequarter.png')
        poster.paste(fit(crop_subject(im), (cols[1] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), '¾ view', font=Flabel, fill=ACCENT)
        x += cols[1]

        # side
        side = Image.open(SHOTS / f'{sid}_side.png')
        poster.paste(fit(crop_subject(side), (cols[2] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), 'Side', font=Flabel, fill=ACCENT)
        x += cols[2]

        # silhouettes side by side, SAME metres-to-pixels scale (target length)
        sil_w, sil_h = (cols[3] - 24) // 2, row_h - 58
        m_panel = sil_panel_model(sid, side, meta, (sil_w, sil_h))
        r_panel = sil_panel_ref(sid, (sil_w, sil_h))
        poster.paste(m_panel, (x + 8, y + 32))
        poster.paste(r_panel, (x + 8 + sil_w + 8, y + 32))
        dr.text((x + 8, y + 4), 'Model silhouette', font=Flabel, fill=SIL_MODEL)
        dr.text((x + 8 + sil_w + 8, y + 4), 'Reference (from the sheet)', font=Flabel, fill=SIL_REF)
        x += cols[3]

        # top for birds/fish, front for moose
        view = 'front' if sid == 'moose' else 'top'
        im = Image.open(SHOTS / f'{sid}_{view}.png')
        poster.paste(fit(crop_subject(im), (cols[4] - 16, row_h - 50)), (x + 4, y + 28))
        dr.text((x + 8, y + 4), 'Front (antlers)' if view == 'front' else 'Top (wingspan / plan)', font=Flabel, fill=ACCENT)

    # footer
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
