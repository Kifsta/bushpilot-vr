#!/usr/bin/env python3
"""Rebuild the broken flying birds with the v2 skin weights (raptor_build.weights_v2).
  blender -b -P fix_fly.py -- --species common_raven|great_horned_owl|snowy_owl [--qa]
Output: /workspace/bird-fix/glb/<species>_fly.glb (same name, same clips: flap / glide, same tri count as before)."""
import sys, argparse, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import raptor_build as rb
import batch1_fly, batch2_fly          # import fills rb.SP with the batch 1 / batch 2 species tables
_here = Path(__file__).resolve().parent   # wildlife/blender/bird_fly_v2
rb.SRC = Path(os.environ.get('SRC_DIR', _here / '../../refs/batch2/glb')); rb.OUT = Path(os.environ.get('OUT_DIR', _here / '../../glb')); rb.QA = Path(os.environ.get('QA_DIR', '/tmp/bird_fly_v2_qa'))
# v2 weights: wing share first (lateral distance beyond the body envelope, tapering toward the tail), head / tail / feet protected
FIX = {
    'common_raven':     dict(w2=True, x_in=0.8, x_out=3.0, ytaper=0.5),
    'great_horned_owl': dict(w2=True, x_in=0.8, x_out=3.5, ytaper=0.5, legs_on=0.0),
    'snowy_owl':        dict(w2=True, x_in=0.8, x_out=3.5, ytaper=0.5, legs_on=0.0),
}
for k, v in FIX.items(): rb.SP[k].update(v)
if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser(); ap.add_argument('--species', required=True); ap.add_argument('--qa', action='store_true')
    a = ap.parse_args(argv); rb.OUT.mkdir(parents=True, exist_ok=True); rb.QA.mkdir(parents=True, exist_ok=True)
    rb.run(a.species, 'fly', a.qa)
