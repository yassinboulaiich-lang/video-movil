import sys,json,os,subprocess
D=os.path.dirname(os.path.abspath(__file__))+'/tx'; os.makedirs(D,exist_ok=True)
g=lambda u,o=None: subprocess.run(['curl','-s','-f','-m','60','-A','generic-client',u]+(['-o',o] if o else []),capture_output=True,check=True).stdout
for i in sys.argv[1:]:
    try:
        f=json.loads(g('https://api.polyhaven.com/files/'+i))
        for m,k in (('Diffuse','d'),('nor_gl','n'),('Rough','r')):
            if m in f: g(f[m]['1k']['jpg']['url'],f'{D}/{i}_{k}.jpg')
        print(i,'ok',[k for k in f][:8])
    except Exception as e: print(i,'FALLO',str(e)[:80])
