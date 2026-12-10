import numpy as np, soundfile as sf
sr=44100; bpm=120; spb=60/bpm; bars=38; dur=bars*4*spb
t=np.arange(int(sr*dur))/sr; out=np.zeros_like(t)
def env(n,a=0.005,d=0.3): x=np.arange(n)/sr; return np.minimum(x/a,1)*np.exp(-x/d)
def put(sig,at):
    i=int(at*sr); n=min(len(sig),len(out)-i); out[i:i+n]+=sig[:n]
kick_n=int(0.4*sr); kx=np.arange(kick_n)/sr
kick=np.sin(2*np.pi*(50+90*np.exp(-kx*30))*kx)*env(kick_n,0.002,0.18)
rng=np.random.default_rng(7); hat=rng.standard_normal(int(0.06*sr))*env(int(0.06*sr),0.001,0.015)*0.12
snare=rng.standard_normal(int(0.2*sr))*env(int(0.2*sr),0.001,0.06)*0.5
prog=[(57,60,64),(53,57,60),(48,52,55),(55,59,62)]  # Am F C G
f=lambda m:440*2**((m-69)/12)
for b in range(bars):
    ch=prog[b%4]; bt=b*4*spb
    intro = b<2
    for k in range(4):
        if not intro: put(kick*2.0, bt+k*spb)
        put(hat, bt+k*spb+spb/2)
        if not intro and k in (1,3): put(snare, bt+k*spb)
    pn=int(4*spb*sr); px=np.arange(pn)/sr
    pad=sum(np.sin(2*np.pi*f(m)*px)+0.3*np.sin(2*np.pi*f(m)*2*px) for m in ch)*0.05*np.minimum(px/0.3,1)*np.exp(-px/3)
    put(pad,bt)
    for k in range(8):
        bn=int(spb/2*sr); bx=np.arange(bn)/sr
        put(np.sign(np.sin(2*np.pi*f(ch[0]-24)*bx))*0.05*env(bn,0.03,0.12), bt+k*spb/2)
    if b>=4:  # arpeggio
        for k in range(8):
            m=(ch[0],ch[1],ch[2],ch[1])[k%4]+12; an=int(spb/2*sr); ax=np.arange(an)/sr
            put(np.sin(2*np.pi*f(m)*ax)*0.05*env(an,0.02,0.15), bt+k*spb/2)
fade=np.minimum(1,(dur-t)/2); out*=fade
out=out/np.max(np.abs(out))*0.9
sf.write("music.wav",np.stack([out,out],1),sr)
print("dur",dur)
