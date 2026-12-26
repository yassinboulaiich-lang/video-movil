"""Alinea el guion conocido con voz.mp3 (DTW contra una voz sintetica de espeak-ng)."""
import ctypes, json, re, sys
import numpy as np, librosa
from ctypes import *
T="""Miraste el celular... y no había sonado.
Ni mensaje, ni llamada, ni nada. Entonces, ¿por qué lo agarraste?
Porque a veces, cuando lo miras, hay premio.
Alguien te escribió. Le dieron like a tu foto. Te sale un video buenísimo.
Otras veces no hay nada. Y ahí está la trampa.
Como nunca sabes cuándo va a tocar, vuelves a probar. Una vez. Y otra. Y otra.
Es como una máquina tragamonedas, pero la llevas en el bolsillo.
Lo miras en la cama. En el baño. En la mesa.
Hasta cuando estás viendo otra pantalla. Y muchas veces ni te das cuenta.
No es solo que te falte voluntad: muchas aplicaciones están hechas para que vuelvas.
La buena noticia es que puedes ponérselo difícil. Hoy apaga los avisos de la app que más tiempo te quita.
Y esta noche, deja el celular lejos de la cama.
Ahora dime: ¿qué app vas a apagar? Te leo.""".split("\n")
class U(Union): _fields_=[("number",c_int),("name",c_char_p),("string",c_char*8)]
class Ev(Structure): _fields_=[("type",c_int),("uid",c_uint),("text_position",c_int),("length",c_int),("audio_position",c_int),("sample",c_int),("user_data",c_void_p),("id",U)]
L=ctypes.CDLL("libespeak-ng.so.1"); sr0=L.espeak_Initialize(1,0,None,0)
L.espeak_SetVoiceByName(b"es-419"); L.espeak_SetParameter(1,190,0)
buf=[]; evs=[]
@CFUNCTYPE(c_int,POINTER(c_short),c_int,POINTER(Ev))
def cb(w,n,e):
    if w and n: buf.append(np.ctypeslib.as_array(w,(n,)).copy())
    i=0
    while e[i].type:
        if e[i].type==1: evs.append((e[i].text_position,e[i].audio_position/1000))
        i+=1
    return 0
L.espeak_SetSynthCallback(cb)
text=" ".join(T)
L.espeak_Synth.argtypes=[c_char_p,c_size_t,c_uint,c_int,c_uint,c_uint,c_void_p,c_void_p]
b=text.encode(); L.espeak_Synth(b,len(b)+1,0,1,0,1,None,None); L.espeak_Synchronize()
ref=np.concatenate(buf).astype(float)/32768
SR=16000;H=160
ref=librosa.resample(ref,orig_sr=sr0,target_sr=SR); y,_=librosa.load(sys.argv[1],sr=SR)
def f(a):
    m=librosa.feature.mfcc(y=a,sr=SR,n_mfcc=20,hop_length=H,n_fft=512,n_mels=40)
    e=np.clip(m[:1],np.percentile(m[0],2),None); m=np.vstack([e*1.0,m[1:]])
    m=(m-m.mean(1,keepdims=True))/m.std(1,keepdims=True)
    d=librosa.feature.delta(m); return np.vstack([m*np.r_[2.5,np.ones(19)][:,None],d*.5])
D,wp=librosa.sequence.dtw(f(ref),f(y),metric="euclidean",step_sizes_sigma=np.array([[1,1],[1,2],[2,1],[0,1],[1,0]]),weights_add=np.array([0,0,0,3,3]),weights_mul=np.array([1.,1.5,1.5,1,1]))
wp=wp[::-1]
rms=20*np.log10(librosa.feature.rms(y=y,frame_length=400,hop_length=H)[0]+1e-6)
sil=rms<-40
def mp(t): 
    i=np.searchsorted(wp[:,0],t*SR/H); return wp[min(i,len(wp)-1),1]*H/SR
words=[]; pos=0
offs=[]
for s,l in enumerate(T):
    for m in re.finditer(r"\S+",l): offs.append((pos+m.start(),s,m.group()))
    pos+=len(l)+1
for o,s,w in offs:
    c=[t for p,t in evs if o<=p-1<o+len(w)]
    words.append(dict(w=w,s=s+1,t=round(float(mp(c[0])),2) if c else None))
json.dump(words,open(sys.argv[2],"w"),ensure_ascii=False)
for s in range(1,14): print(s," ".join(f"{x['w']}@{x['t']}" for x in words if x['s']==s))
