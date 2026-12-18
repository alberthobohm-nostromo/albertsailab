import numpy as np, io, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="fonts/tty/typebox/ts101/TTY28RA-Book.ttf"
# find pixel size giving cap height 90
def cap(sz):
    f=ImageFont.truetype(F,sz); im=Image.new("L",(sz*3,sz*3),0); d=ImageDraw.Draw(im)
    d.text((sz,sz),"H",font=f,fill=255); b=im.getbbox(); return b[3]-b[1],f
lo,hi=10,400
for _ in range(40):
    mid=(lo+hi)//2; h,_f=cap(mid)
    if h<90: lo=mid+1
    else: hi=mid
SZ=lo; h,font=cap(SZ); print("font size",SZ,"cap height",h)
WS=1.31           # width scale, per report
BLUR=16.0         # gaussian sigma, scan px
CELL=224          # cell wide enough for 3-sigma skirt
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
cells=[]
for ch in A:
    big=Image.new("L",(CELL*3,CELL*3),0); d=ImageDraw.Draw(big)
    d.text((CELL*1.5,CELL*1.5),ch,font=font,fill=255,anchor="ms")   # ms = middle of baseline
    bb=big.getbbox()
    # stretch width about the glyph centre
    w2=int(big.width*WS)
    big=big.resize((w2,big.height),Image.LANCZOS)
    # recompute anchor: baseline y stays, x centre scales
    cx=int(CELL*1.5*WS); cy=int(CELL*1.5)
    # crop a cell centred on the glyph's horizontal centre and on cap middle (baseline - 45)
    bb=big.getbbox()
    gcx=(bb[0]+bb[2])//2
    top=cy-45-CELL//2+45//1  # centre vertically on the cap box middle
    top=cy-45//1-CELL//2+45  # = cy - CELL//2  (cap middle sits at baseline-45)
    top=(cy-45)-CELL//2
    cell=big.crop((gcx-CELL//2,top,gcx+CELL//2,top+CELL))
    a=np.asarray(cell,np.float32)/255.
    a=np.asarray(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(BLUR)),np.float32)/255.
    cells.append(a)
mx=max(c.max() for c in cells); print("peak ink after blur",round(float(mx),3))
atlas=np.concatenate([np.clip(c/mx,0,1) for c in cells],axis=1)
Image.fromarray((atlas*255).astype(np.uint8)).save("img/glyphs.jpg",quality=88)
json.dump(dict(cell=CELL,letters=A,pitch=114.85,blur=BLUR,capsize=SZ),open("img/glyphs.json","w"))
print("atlas",atlas.shape)
