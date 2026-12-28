import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
SR=44100; rng=np.random.default_rng(2)
D=[('wide1',100),('close1',66),('fit',110),('close2',64),('wide2',54),('end',84)]
st={};t=0
for n,f in D: st[n]=t; t+=f/24
T=t; N=int(T*SR)+1; mix=np.zeros(N)
def put(x,at,g=1):
    i=int(at*SR); x=x[:max(0,N-i)]; mix[i:i+len(x)]+=x*g
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def rattle(d,hard):
    n=int(d*SR); y=bp(rng.normal(size=n),70,420)*(.35 if hard else .16)
    if hard:
        y+=bp(rng.normal(size=n),900,4200)*.12
        s=0
        while s<d-.06:   # wheels crossing joints: clack pairs
            for o,a in((0,1),(.031,.7)):
                m=int(.05*SR); tt=np.arange(m)/SR; f=rng.uniform(170,260)
                c=(np.sin(2*np.pi*f*tt)*np.exp(-tt*70)+.6*bp(rng.normal(size=m),1200,6000)*np.exp(-tt*160)+.3*np.sin(2*np.pi*f*5.3*tt)*np.exp(-tt*110))*a*rng.uniform(.6,1)
                i=int((s+o)*SR); c=c[:max(0,n-i)]; y[i:i+len(c)]+=c
            s+=rng.uniform(.085,.115)
    k=int(.02*SR); y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k); return y
put(rattle(100/24,1),0,.34); put(rattle(66/24,1),st['close1'],.55)
put(rattle(64/24,0),st['close2'],.3); put(rattle(54/24,0),st['wide2'],.16)
def tone(f,d,dec): tt=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*dec)
for n in range(9):  # light switches
    put(bp(rng.normal(size=900),1500,7000)*np.exp(-np.arange(900)/120),(14+n*7.5)/24,.35)
    put(bp(rng.normal(size=900),1000,5000)*np.exp(-np.arange(900)/120),st['wide2']+(6+n*3.6)/24,.25)
m=int(.7*SR); w=bp(rng.normal(size=m),300,2500)*np.sin(np.pi*np.arange(m)/m)**2; put(w,st['fit']+.95,.35)
tt=np.arange(int(.16*SR))/SR; put(np.sin(2*np.pi*(180*tt+900*tt**2))*np.exp(-tt*22),st['fit']+47/24,.8)
for i in range(4): tt=np.arange(int(.1*SR))/SR; put(np.sin(2*np.pi*((380+90*i)*tt+1500*tt**2))*np.exp(-tt*35),st['end']+(4+4*i)/24,.4)
# soft music from fit to end: plucked chords
ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,220,261.6,329.6],[196,246.9,293.7,392]]
t0=st['fit']; b=60/104; k=0
while t0+k*b/2<T-.3:
    c=ch[(k//8)%4]; f=c[[0,2,1,3,2,1,3,2][k%8]]; g=.35 if t0+k*b/2<st['close2'] or t0+k*b/2>=st['end'] else .13
    put(tone(f*2,.6,7)+.3*tone(f*4,.6,12),t0+k*b/2,.16*g/.35)
    if k%8==0: put(tone(c[0]/2,1.6,2),t0+k*b/2,.3*g/.35)
    k+=1
bed=mix; vo=np.zeros(N)
def say(i,at):
    sr,x=wavfile.read(f'vo{i}.wav'); x=x.astype(float)/32768; x=resample_poly(x,SR,sr); j=np.where(abs(x)>.01)[0]; x=x[j[0]:j[-1]]; x=x/np.sqrt(np.mean(x**2))*.14
    a=int(at*SR); x=x[:N-a]; vo[a:a+len(x)]+=x; print(i,round(at,2),round(at+len(x)/SR,2),'/',round(T,2))
say(1,.15);say(2,st['close1']+.3);say(3,st['fit']+.2);say(4,st['close2']+.35);say(5,st['wide2']+.35);say(6,st['end']+.15)
env=np.convolve(abs(vo),np.ones(4000)/4000,'same'); duck=1-.5*np.clip(env/.05,0,1)
y=np.tanh((bed*duck+vo*1.5)*1.1); y[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR)); y/=abs(y).max()/.95
wavfile.write('mix.wav',SR,(y*32767).astype(np.int16)); print(st)
for n,f in D: a=int(st[n]*SR); print(n,'bed rms',round(float(np.sqrt(np.mean(bed[a:a+int(f/24*SR)]**2))),4))
