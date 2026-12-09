#!/usr/bin/env python3
"""Batch 1 flying birds (snowy owl, willow ptarmigan, spruce grouse, belted kingfisher, harlequin duck): Rodin 2.5 *_fly.glb -> game GLB
with the raptor_build recipe (mirror-symmetrise, lengthen wings to a real span, flat-shade, 2-bone wings + body/head/tail/legs, strong 'flap' + 'glide').
  /home/box/bin/blender -b -P batch1_fly.py -- --species snowy_owl [--qa]
Free (Blender only). Output: /workspace/bird-fix/out/<species>_fly.glb"""
import sys, json, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import raptor_build as rb
rb.SRC = Path('/workspace/bp-sset/wildlife/refs/batch2/glb'); rb.OUT = Path(__import__('os').environ.get('OUT_DIR','/workspace/bird-fix/out')); rb.QA = Path('/workspace/bird-fix/out/qa')
rb.SP.update({
    'snowy_owl':        {'src': 'snowy_owl',        'len': 0.58, 'span': 1.45, 'flap_frames': 14, 'glide_frames': 120, 'glide_deg': 9.0,  'flap_c': 10.0, 'flap_up': 46.0, 'flap_dn': 40.0, 'core': 0.14, 'kmax': 1.8},
    'willow_ptarmigan': {'src': 'willow_ptarmigan', 'len': 0.37, 'span': 0.60, 'flap_frames': 10, 'glide_frames': 120, 'glide_deg': 20.0, 'flap_c': 14.0, 'flap_up': 56.0, 'flap_dn': 46.0, 'core': 0.16, 'kmax': 2.2},
    'spruce_grouse':    {'src': 'spruce_grouse',    'len': 0.40, 'span': 0.56, 'flap_frames': 10, 'glide_frames': 120, 'glide_deg': 20.0, 'flap_c': 14.0, 'flap_up': 56.0, 'flap_dn': 46.0, 'core': 0.16, 'kmax': 2.2},
    'belted_kingfisher':{'src': 'belted_kingfisher','len': 0.33, 'span': 0.52, 'flap_frames': 10, 'glide_frames': 120, 'glide_deg': 8.0,  'flap_c': 12.0, 'flap_up': 52.0, 'flap_dn': 44.0, 'core': 0.14, 'kmax': 2.0},
    'harlequin_duck':   {'src': 'harlequin_duck',   'len': 0.42, 'span': 0.66, 'flap_frames': 10, 'glide_frames': 120, 'glide_deg': 6.0,  'flap_c': 10.0, 'flap_up': 52.0, 'flap_dn': 42.0, 'core': 0.16, 'kmax': 2.2},
})
if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser(); ap.add_argument('--species', required=True); ap.add_argument('--qa', action='store_true')
    a = ap.parse_args(argv); rb.QA.mkdir(parents=True, exist_ok=True); rb.OUT.mkdir(parents=True, exist_ok=True); rb.run(a.species, 'fly', a.qa)
