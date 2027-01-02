"""baja modelos/HDRI CC0 de Poly Haven: python baja.py <res> id..."""
import sys,json,os,subprocess
from concurrent.futures import ThreadPoolExecutor as T
D=os.path.dirname(os.path.abspath(__file__)); res=sys.argv[1]
def g(u,o=None):
    c=['curl','-s','-f','-m','100','-A','generic-client',u]+(['-o',o] if o else []); return subprocess.run(c,capture_output=True,check=True).stdout
def uno(i):
    try:
        f=json.loads(g('https://api.polyhaven.com/files/'+i))
        if 'hdri' in f: o=f'{D}/{i}.hdr'; os.path.exists(o) or g(f['hdri'][res]['hdr']['url'],o); return i+' hdri'
        x=f['gltf'][res if res in f['gltf'] else '1k']['gltf']; d=f'{D}/{i}'; os.makedirs(d,exist_ok=True); g(x['url'],f'{d}/{i}.gltf')
        for k,v in x['include'].items(): p=f'{d}/{k}'; os.makedirs(os.path.dirname(p),exist_ok=True); g(v['url'],p)
        return i+' ok'
    except Exception as e: return f'{i} FALLO {e}'[:120]
with T(8) as p: print(*p.map(uno,sys.argv[2:]),sep='\n')
