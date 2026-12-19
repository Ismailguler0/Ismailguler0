import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, apartman1 as P
ts = [float(x) for x in sys.argv[2].split(',')]
ims = [cv2.resize(P.frame_at(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]
while len(ims) % 5: ims.append(np.zeros_like(ims[0]))
rows = [np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR)); print('ok')
