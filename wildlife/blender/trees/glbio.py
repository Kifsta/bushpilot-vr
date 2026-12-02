import json, struct, numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(path):
    b=open(path,'rb').read()
    magic,ver,ln=struct.unpack('<III',b[:12]); off=12
    js=None;bin_=None
    while off<ln:
        cl,ct=struct.unpack('<II',b[off:off+8]); d=b[off+8:off+8+cl]; off+=8+cl
        if ct==0x4E4F534A: js=json.loads(d)
        elif ct==0x004E4942: bin_=d
    return js,bin_
def acc(js,bin_,i):
    a=js['accessors'][i]; bv=js['bufferViews'][a['bufferView']]
    n=NC[a['type']]; dt=np.dtype(CT[a['componentType']])
    o=bv.get('byteOffset',0)+a.get('byteOffset',0)
    stride=bv.get('byteStride',n*dt.itemsize)
    if stride==n*dt.itemsize:
        arr=np.frombuffer(bin_,dtype=dt,count=a['count']*n,offset=o).reshape(a['count'],n)
    else:
        arr=np.zeros((a['count'],n),dt)
        for k in range(a['count']):
            arr[k]=np.frombuffer(bin_,dtype=dt,count=n,offset=o+k*stride)
    return arr,a
def prims(js,bin_):
    out=[]
    for m in js['meshes']:
        for p in m['primitives']:
            at=p['attributes']; d={}
            for k,v in at.items(): d[k]=acc(js,bin_,v)
            if 'indices' in p: d['idx']=acc(js,bin_,p['indices'])
            d['mat']=p.get('material')
            out.append(d)
    return out
