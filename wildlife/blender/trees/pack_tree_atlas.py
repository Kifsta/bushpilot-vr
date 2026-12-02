import sys, json, numpy as np
from pathlib import Path
from PIL import Image
sys.path.insert(0,'/workspace/qa-wild1/treelod/work')
import pack_atlas as PA
COLS,ROWS=16,8
def pack(man, key, dest, iters=10):
    cell=int(man['cell']); nv=int(man['n_views']); W,H=COLS*cell,ROWS*cell
    atlas=Image.new('RGBA',(W,H),(0,0,0,0))
    for s_i,sid in enumerate(man['species_order']):
        for v_i,path in enumerate(man[key][sid]):
            idx=s_i*nv+v_i; col,row=idx%COLS,idx//COLS
            im=Image.open(path).convert('RGBA')
            atlas.paste(im,(col*cell,H-(row+1)*cell))
    atlas=PA.dilate_color_np(atlas,iters=iters,normals=(key=='tiles_n'))
    atlas.save(dest,'PNG'); return atlas
if __name__=='__main__':
    w=Path(sys.argv[1]); man=json.loads((w/'tiles.json').read_text())
    pack(man,'tiles',Path(sys.argv[2]))
    if man['tiles_n'].get('conifer'): pack(man,'tiles_n',Path(sys.argv[3]))
