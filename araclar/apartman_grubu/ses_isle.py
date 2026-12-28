import numpy as np
from scipy.io import wavfile
sr, x = wavfile.read('ses_ham.wav'); x = x.astype(np.float32)/32768
w = int(sr*0.01); n = len(x)//w
rms = np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12); db = 20*np.log10(rms)
sil = db < -35
segs=[]; i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        if (j-i)*0.01>=0.25: segs.append((i*0.01,j*0.01))
        i=j
    else: i+=1
dur=len(x)/sr
keep=[]; cur=0.0
for a,b in segs:
    if a<=0.01: cur=max(cur,b-0.16); continue
    if b>=dur-0.01: keep.append((cur,a+0.16)); cur=None; break
    keep.append((cur,a+0.16)); cur=b-0.16
if cur is not None: keep.append((cur,dur))
out=np.concatenate([x[int(a*sr):int(b*sr)] for a,b in keep if b>a])
print('segs',len(segs),'out dur',len(out)/sr)
wavfile.write('ses_kesik.wav',sr,(out*32767).astype(np.int16))
