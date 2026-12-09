#!/usr/bin/env python3
"""Batch 2 flying birds -> game GLBs (raptor_build recipe; the hummingbird also gets a 'hover' figure-8 clip).
  blender -b -P batch2_fly.py -- --species bald_eagle      Output: /workspace/bird-fix/out/<species>_fly.glb"""
import sys, json, argparse, math
from pathlib import Path
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
import raptor_build as rb
import anim_jay as aj
rb.SRC = Path('/workspace/bp-sset/wildlife/refs/batch2/glb'); rb.OUT = Path(__import__('os').environ.get('OUT_DIR','/workspace/bird-fix/out')); rb.QA = Path('/workspace/bird-fix/out/qa')
def sp(src, ln, span, ff, gd, fc, up, dn, core, kmax): return {'src': src, 'len': ln, 'span': span, 'flap_frames': ff, 'glide_frames': 120, 'glide_deg': gd, 'flap_c': fc, 'flap_up': up, 'flap_dn': dn, 'core': core, 'kmax': kmax}
rb.SP.update({
    'bald_eagle':          sp('bald_eagle', 0.85, 2.00, 15, 7.0, 8.0, 40.0, 36.0, 0.14, 1.7),
    'black_capped_chickadee': sp('black_capped_chickadee', 0.13, 0.20, 6, 18.0, 14.0, 56.0, 46.0, 0.16, 2.2),
    'horned_puffin':       sp('horned_puffin', 0.30, 0.58, 6, 8.0, 10.0, 50.0, 40.0, 0.16, 2.4),
    'rufous_hummingbird':  sp('rufous_hummingbird', 0.085, 0.115, 4, 14.0, 10.0, 56.0, 46.0, 0.16, 2.4),
    'common_raven':        sp('common_raven', 0.64, 1.10, 12, 10.0, 10.0, 46.0, 40.0, 0.15, 2.0),
    'great_horned_owl':    sp('great_horned_owl', 0.50, 1.30, 14, 9.0, 10.0, 46.0, 40.0, 0.14, 1.8),
    'gray_jay':            sp('gray_jay', 0.29, 0.46, 9, 14.0, 12.0, 52.0, 44.0, 0.15, 2.2),
    'canada_goose':        sp('canada_goose', 0.80, 1.35, 12, 6.0, 8.0, 44.0, 38.0, 0.15, 2.0),
    'trumpeter_swan':      sp('trumpeter_swan', 1.35, 2.00, 15, 5.0, 8.0, 42.0, 36.0, 0.15, 1.8),
    'sandhill_crane':      sp('sandhill_crane', 1.05, 1.95, 15, 6.0, 8.0, 42.0, 36.0, 0.14, 1.9),
    'mallard':             sp('mallard', 0.52, 0.84, 9, 7.0, 10.0, 52.0, 42.0, 0.16, 2.2),
    'common_loon':         sp('common_loon', 0.82, 1.28, 10, 6.0, 10.0, 50.0, 42.0, 0.16, 2.2),
})
orig_run = rb.run
def animate_hover(arm, S, D0, n=8):
    """a hummingbird hover: wings near level, swept forward / back in quadrature with the up / down stroke = a figure of eight at the tip"""
    act = aj.new_action(arm, 'hover')
    for fr in range(n + 1):
        ph = fr / n * 2 * math.pi; aj.zero_pose(arm)
        rb.pose_wings(arm, 6.0 + 38.0 * math.sin(ph), -10.0 * math.sin(ph + 0.8), D0)
        sw = math.radians(34.0) * math.cos(ph)
        aj.rot_around_world(arm.pose.bones['wing_L_upper'], (0, 0, 1), -sw); aj.rot_around_world(arm.pose.bones['wing_R_upper'], (0, 0, 1), sw)
        arm.pose.bones['body'].location = Vector((0, 0, 0.004 * S * math.sin(2 * ph)))
        aj.insert_keys(arm, fr)
    aj.set_action_range(act, 0, n); return act
if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser(); ap.add_argument('--species', required=True); ap.add_argument('--qa', action='store_true')
    a = ap.parse_args(argv); rb.QA.mkdir(parents=True, exist_ok=True); rb.OUT.mkdir(parents=True, exist_ok=True)
    if a.species == 'rufous_hummingbird':
        _fb = rb.animate_glide_raptor
        def glide_plus(arm, c, S, D0):
            r = _fb(arm, c, S, D0); animate_hover(arm, S, D0); return r
        rb.animate_glide_raptor = glide_plus
    rb.run(a.species, 'fly', a.qa)
