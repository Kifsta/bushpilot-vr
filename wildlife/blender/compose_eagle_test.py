#!/usr/bin/env python3
"""Compose /workspace/qa-wild1/eagle-test.png and compute silhouette IoU."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageChops

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
OUTLINE_DIR = ROOT / "refs" / "eagle" / "outlines"
QA = Path("/workspace/qa-wild1/eagle-test")
GRID = Path("/workspace/qa-wild1/eagle-test.png")
PASS4_SHOTS = Path("/workspace/qa-wild1/shots")
LIB_SHOTS = Path("/workspace/qa-wild1/lib-shots")
REFS = ROOT / "refs" / "eagle" / "photos"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = Path("/usr/share/fonts/truetype/dejavu") / name
    try:
        return ImageFont.truetype(str(path), size)
    except Exception:
        return ImageFont.load_default()


def load_mask(path):
    im = Image.open(path).convert("L")
    arr = np.array(im)
    return (arr > 127).astype(np.uint8), im


def iou(a, b):
    inter = np.logical_and(a, b).sum()
    union = np.logical_or(a, b).sum()
    if union == 0:
        return 0.0
    return float(inter) / float(union)


def overlay_masks(ref, new, size=None):
    """Ref = red, new = cyan, overlap = white, on dark."""
    h, w = ref.shape
    rgb = np.zeros((h, w, 3), np.uint8)
    rgb[:] = (18, 18, 20)
    # ref only
    only_r = (ref == 1) & (new == 0)
    only_n = (new == 1) & (ref == 0)
    both = (ref == 1) & (new == 1)
    rgb[only_r] = (200, 50, 50)
    rgb[only_n] = (40, 180, 200)
    rgb[both] = (240, 240, 230)
    im = Image.fromarray(rgb, "RGB")
    if size:
        im = im.resize(size, Image.Resampling.NEAREST)
    return im


def compute_all():
    outlines = json.loads((OUTLINE_DIR / "outlines.json").read_text())
    meta = json.loads((QA / "meta.json").read_text()) if (QA / "meta.json").exists() else {}
    results = {}
    for key in ("top_soar", "side_soar", "side_perch", "front_perch"):
        ref_path = OUTLINE_DIR / f"{key}.png"
        sil_path = QA / f"sil_{key}.png"
        if not sil_path.exists() or not ref_path.exists():
            results[key] = {"iou": None, "note": "missing"}
            continue
        ref, ref_im = load_mask(ref_path)
        new, new_im = load_mask(sil_path)
        # Same camera/scale is intended; if sizes differ, resize new to ref.
        if new.shape != ref.shape:
            new_im = new_im.resize(ref_im.size, Image.Resampling.NEAREST)
            new = (np.array(new_im) > 127).astype(np.uint8)
        val = iou(ref, new)
        ov = overlay_masks(ref, new)
        ov_path = QA / f"iou_{key}.png"
        ov.save(ov_path)
        results[key] = {
            "iou": round(val, 4),
            "overlay": str(ov_path),
            "ref_px": int(ref.sum()),
            "new_px": int(new.sum()),
        }
        print(f"IoU {key:12s}  {val:.3f}   ref={int(ref.sum())} new={int(new.sum())}")
    (QA / "iou.json").write_text(json.dumps(results, indent=2))
    return results, meta, outlines


def fit(im, box, bg=(36, 38, 34)):
    """Letterbox image into box (w,h)."""
    tw, th = box
    canvas = Image.new("RGB", (tw, th), bg)
    if im.mode != "RGB":
        im = im.convert("RGB")
    im = ImageOps.contain(im, (tw, th), Image.Resampling.LANCZOS)
    canvas.paste(im, ((tw - im.width) // 2, (th - im.height) // 2))
    return canvas


def label_bar(draw, xy, w, h, text, fill=(20, 22, 20)):
    x, y = xy
    draw.rectangle([x, y, x + w, y + h], fill=fill)
    draw.text((x + 8, y + 5), text, font=font(15), fill=(235, 230, 210))


def compose(results, meta):
    # Layout: title + 4 rows of comparison + style/binoc row
    # Row 1: top soar — ref outline | new sil/beauty | pass-4 top | IoU overlay
    # Row 2: side soar — ref | new | pass-4 side (flight) | IoU
    # Row 3: side perch — ref | new perch | pass-4 perch side | IoU
    # Row 4: 3/4 soar photo | new 3/4 | pass-4 3/4 | notes
    # Row 5: perch photo | new perch 3/4 | Quaternius wolf | Quaternius fox
    # Row 6: binoc new | binoc pass-4 (or dist) | front new | front ref
    CELL_W, CELL_H = 520, 400
    BAR = 28
    COLS = 4
    ROWS = 6
    MARGIN = 24
    GAP = 10
    HEADER = 118
    FOOT = 56
    W = MARGIN * 2 + COLS * CELL_W + (COLS - 1) * GAP
    H = HEADER + FOOT + ROWS * (CELL_H + BAR) + (ROWS - 1) * GAP + MARGIN
    canvas = Image.new("RGB", (W, H), (236, 230, 214))
    d = ImageDraw.Draw(canvas)

    d.text((MARGIN, 16), "Bush Pilot VR  —  Bald eagle method test  (v2 vs pass 4)",
           font=font(28, True), fill=(32, 30, 24))
    tris = meta.get("tris") or meta.get("measured", {}).get("tris")
    meas = meta.get("measured") or {}
    span = meas.get("span")
    length = meas.get("length")
    le = meta.get("lengthError")
    se = meta.get("spanError")
    def pct(e):
        if e is None:
            return "?"
        return f"{e*100:+.1f}%"
    iou_top = (results.get("top_soar") or {}).get("iou")
    iou_side = (results.get("side_soar") or {}).get("iou")
    iou_perch = (results.get("side_perch") or {}).get("iou")
    iou_front = (results.get("front_perch") or {}).get("iou")
    summary = (
        f"Close mesh  {tris} tris    length {length:.2f} m ({pct(le)} vs 0.90)    "
        f"span {span:.2f} m ({pct(se)} vs 2.20)    "
        f"IoU   top {iou_top}   side-soar {iou_side}   side-perch {iou_perch}   front {iou_front}"
        if isinstance(length, float) and isinstance(span, float)
        else f"tris={tris}  IoU top={iou_top} side={iou_side}"
    )
    d.text((MARGIN, 52), summary, font=font(16), fill=(50, 46, 38))
    d.text((MARGIN, 76),
           "Ref outlines are ortho construction drawings (PD photo + 0.90×2.20 m sheet).  "
           "IoU overlay: red = outline only, cyan = model only, cream = overlap.  "
           "Pass-4 tiles are the 257c821 organic pipeline.  Quaternius is the style bar.",
           font=font(13), fill=(80, 74, 62))

    def cell(c, r):
        x = MARGIN + c * (CELL_W + GAP)
        y = HEADER + r * (CELL_H + BAR + GAP)
        return x, y

    def put(c, r, im, caption, bar_fill=(32, 34, 30)):
        x, y = cell(c, r)
        if im is not None:
            canvas.paste(fit(im, (CELL_W, CELL_H)), (x, y))
        else:
            ImageDraw.Draw(canvas).rectangle([x, y, x+CELL_W, y+CELL_H], fill=(50, 50, 48))
        label_bar(d, (x, y + CELL_H), CELL_W, BAR, caption, bar_fill)

    def open_img(*candidates):
        for p in candidates:
            if p is None:
                continue
            p = Path(p)
            if p.exists():
                return Image.open(p).convert("RGB")
        return None

    # Row 0 — top soar
    put(0, 0, open_img(OUTLINE_DIR / "top_soar.png"), "Reference  —  top soar outline")
    put(1, 0, open_img(QA / "new_soar_top.png", QA / "sil_top_soar.png"), "New v2  —  top (soar bind)")
    put(2, 0, open_img(PASS4_SHOTS / "bald_eagle_top.png"), "Pass 4  —  top (flight)")
    cap = f"IoU top soar  {iou_top}" if iou_top is not None else "IoU top — n/a"
    put(3, 0, open_img(QA / "iou_top_soar.png"), cap, (70, 28, 24) if (iou_top or 0) < 0.85 else (24, 60, 36))

    # Row 1 — side soar
    put(0, 1, open_img(OUTLINE_DIR / "side_soar.png"), "Reference  —  side soar outline (sagittal)")
    put(1, 1, open_img(QA / "new_soar_side.png", QA / "sil_side_soar.png"), "New v2  —  side (soar bind)")
    put(2, 1, open_img(PASS4_SHOTS / "bald_eagle_threequarter.png"), "Pass 4  —  3/4 flight")
    cap = f"IoU side soar  {iou_side}" if iou_side is not None else "IoU side — n/a"
    put(3, 1, open_img(QA / "iou_side_soar.png"), cap, (70, 28, 24) if (iou_side or 0) < 0.85 else (24, 60, 36))

    # Row 2 — side perch
    put(0, 2, open_img(OUTLINE_DIR / "side_perch.png", REFS / "perch_side_sky.jpg"),
        "Reference  —  side perch outline")
    put(1, 2, open_img(QA / "new_perch_side.png"), "New v2  —  side perched")
    put(2, 2, open_img(PASS4_SHOTS / "bald_eagle_side.png"), "Pass 4  —  side perched")
    cap = f"IoU side perch  {iou_perch}" if iou_perch is not None else "IoU perch — n/a"
    put(3, 2, open_img(QA / "iou_side_perch.png"), cap, (70, 28, 24) if (iou_perch or 0) < 0.85 else (24, 60, 36))

    # Row 3 — 3/4 soar photo vs models
    put(0, 3, open_img(REFS / "soar_spread.jpg", REFS / "flight_threequarter.jpg"),
        "PD ref  —  soar_spread.jpg  (public domain)")
    put(1, 3, open_img(QA / "new_soar_threequarter.png"), "New v2  —  3/4 soaring")
    put(2, 3, open_img(PASS4_SHOTS / "bald_eagle_threequarter.png"), "Pass 4  —  3/4 flight")
    put(3, 3, open_img(REFS / "flight_underside_tail.jpg"),
        "PD ref  —  tail fan + hook  (BLM, public domain)")

    # Row 4 — perch photo, new perch, style bar
    put(0, 4, open_img(REFS / "perch_threequarter_fws.jpg", REFS / "perch_on_post.jpg"),
        "PD ref  —  perched 3/4  (USFWS, public domain)")
    put(1, 4, open_img(QA / "new_perch_threequarter.png"), "New v2  —  3/4 perched")
    put(2, 4, open_img(LIB_SHOTS / "q_wolf.png"), "Style bar  —  Quaternius wolf (CC0)")
    put(3, 4, open_img(LIB_SHOTS / "q_fox.png"), "Style bar  —  Quaternius fox (CC0)")

    # Row 5 — binoc + front
    put(0, 5, open_img(QA / "new_binoc_soar.png"), "New v2  —  binocular (80 m, 8×, 70° HFOV)")
    put(1, 5, open_img(PASS4_SHOTS / "bald_eagle_binoc.png", PASS4_SHOTS / "bald_eagle_dist_60.png"),
        "Pass 4  —  binocular / 60 m")
    put(2, 5, open_img(QA / "new_perch_front.png"), "New v2  —  front perched")
    cap = f"IoU front perch  {iou_front}" if iou_front is not None else "Front outline"
    put(3, 5, open_img(QA / "iou_front_perch.png", OUTLINE_DIR / "front_perch.png",
                      REFS / "perch_front.jpg"), cap)

    d.text((MARGIN, H - FOOT + 12),
           "wildlife/glb/bald_eagle_v2.glb is the test mesh (pass-4 bald_eagle.glb is unchanged).  "
           "Photos are U.S. federal public domain (see wildlife/refs/eagle/SOURCES.md).  "
           "Not committed: /workspace/qa-wild1/  and library packs.",
           font=font(12), fill=(70, 66, 55))
    GRID.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(GRID, quality=92)
    print(f"WROTE {GRID} {canvas.size}")
    return GRID


def main():
    results, meta, _ = compute_all()
    compose(results, meta)


if __name__ == "__main__":
    main()
