import cv2, numpy as np, sys
U='/root/.claude/uploads/7f5cfe57-830c-5aca-8aff-9dfb95ecb1bc/'
names={'izgara_yakin':'19de1156-image.png','arka_34':'5ead966d-image.png','on_34':'4874e616-image.png','izgara_ust':'1bae5eae-image.png',
       'jant':'961322ac-image.png','stop_yakin':'bf3087b9-image.png','arka_34b':'53a0fabd-image.png','on_34_isik':'21d546c1-image.png'}
for k,f in names.items():
    im=cv2.imread(U+f); h,w=im.shape[:2]
    sx,sy=w/924,h/2000
    m=np.zeros(im.shape[:2],np.uint8)
    cv2.rectangle(m,(int(14*sx),int(694*sy)),(int(292*sx),int(1052*sy)),255,-1)
    small=cv2.resize(im,(w//4,h//4)); ms=cv2.resize(m,(w//4,h//4))
    inp=cv2.inpaint(small,ms,9,cv2.INPAINT_TELEA)
    big=cv2.resize(inp,(w,h),interpolation=cv2.INTER_CUBIC)
    im[m>0]=big[m>0]
    im=im[int(110*sy):int(1795*sy)]
    H=im.shape[0]; W=int(H*9/16)
    x0=max(0,(im.shape[1]-W)//2); im=im[:, x0:x0+W] if W<=im.shape[1] else cv2.copyMakeBorder(im,0,0,(W-im.shape[1])//2,W-im.shape[1]-(W-im.shape[1])//2,cv2.BORDER_REPLICATE)
    im=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'foto/{k}.png',im)
    print(k,im.shape)
