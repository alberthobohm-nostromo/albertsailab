import numpy as np, json, os
from PIL import Image
os.makedirs("site/out/ramey-memo/a",exist_ok=True)
def L(p): return np.asarray(Image.open(p).convert("L"),np.float32)
def save(a,p,q=86):
    a=np.clip(a,0,255).astype(np.uint8); Image.fromarray(a).save("site/out/ramey-memo/a/"+p,quality=q,optimize=True)
    return os.path.getsize("site/out/ramey-memo/a/"+p)
def stretch(a,lo=0.5,hi=99.5):
    p0,p1=np.percentile(a,[lo,hi]); return np.clip((a-p0)/(p1-p0),0,1)*255
G=np.asarray(Image.open("img/glyphs.jpg").convert("L"),np.float32)/255.
M=json.load(open("img/glyphs.json")); C=M["cell"]; AL=M["letters"]
def compose(word,xs,W,H,cy,scale):
    out=np.zeros((H,W),np.float32); c2=max(2,int(C*scale))
    g={ch:np.asarray(Image.fromarray((G[:,AL.index(ch)*C:(AL.index(ch)+1)*C]*255).astype(np.uint8)).resize((c2,c2),Image.LANCZOS),np.float32)/255. for ch in set(word)}
    for ch,x in zip(word,xs):
        x0=int(round(x-c2/2)); y0=int(round(cy-c2/2))
        xa,xb=max(0,x0),min(W,x0+c2); ya,yb=max(0,y0),min(H,y0+c2)
        if xa<xb and ya<yb: out[ya:yb,xa:xb]=np.maximum(out[ya:yb,xa:xb],g[ch][ya-y0:yb-y0,xa-x0:xb-x0])
    return out
man={}
# ---- line 2: strip im-009 covers scan 3560..8860 at 0.5 ; line 3: im-008 covers 3020..5200 at 0.5
l2=L("img/im-009.png"); l3=L("img/im-008.png")
print("l2",l2.shape,"l3",l3.shape)
def calib(im,X0,word,xs):
    H,W=im.shape; ink=im.mean()-im; ink-=ink.mean(); best=None
    for cy in np.arange(H*0.25,H*0.75,1.0):
        p=compose(word,[(x-X0)*0.5 for x in xs],W,H,cy,0.5); m=p>0.02
        r=np.corrcoef(p[m],ink[m])[0,1]
        if best is None or r>best[1]: best=(float(cy),float(r))
    return best
c3=calib(l3,3020,"FORT",[3483.3,3597.2,3709.1,3821.3])
c2=calib(l2,3560,"THE",[3731.5,3848.9,3966.4])
print("cap-middle y: L3",c3,"L2",c2)
CY2,CY3=36.0,36.0  # joint fit over four control words on line 2 and FORT on line 3
# upscale both strips to scan scale
def up2(im): return np.asarray(Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((im.shape[1]*2,im.shape[0]*2),Image.LANCZOS),np.float32)
L2=up2(l2); L3=up2(l3); CY2*=2; CY3*=2
def crop(im,X0,a,b,cy,name,pad=100):
    x0=int((a-X0)-pad); x1=int((b-X0)+pad)
    c=im[:,x0:x1]
    save(stretch(c,0.3,99.9),name)
    return dict(file=name,x0=X0+x0,w=c.shape[1],h=c.shape[0],cy=cy)
man['word7']=crop(L2,3560,4193.5,4882.6,CY2,"word7.jpg")
man['word5']=crop(L2,3560,5893.2,6345.5,CY2,"word5.jpg")
man['fort'] =crop(L3,3020,3483.3,3821.3,CY3,"fort.jpg")
save(stretch(L3,0.3,99.9),"line3.jpg"); man['line3']=dict(file="line3.jpg",x0=3020,w=L3.shape[1],h=L3.shape[0],cy=CY3)
save(stretch(L2,0.4,99.8),"line2.jpg",82); man['line2']=dict(file="line2.jpg",x0=3560,w=L2.shape[1],h=L2.shape[0],cy=CY2)
A0,B0=3800,5400                      # 1600 scan px window around the disputed word, for the zoom story
cw=L2[:,(A0-3560):(B0-3560)]
save(stretch(cw,0.4,99.8),"linewin.jpg",88); man['linewin']=dict(file="linewin.jpg",x0=A0,w=cw.shape[1],h=cw.shape[0],cy=CY2)
# sheet + contact + grain + cell
sh=L("img/im-000.png"); save(stretch(sh,0.5,99.5),"sheet.jpg",84); man['sheet']=dict(file="sheet.jpg",w=sh.shape[1],h=sh.shape[0])
ct=np.asarray(Image.open("img/im-004.png").convert("RGB")); Image.fromarray(ct).save("site/out/ramey-memo/a/contact.jpg",quality=82,optimize=True); man['contact']=dict(file="contact.jpg",w=ct.shape[1],h=ct.shape[0])
for k,i in (("g55",5),("g70",6),("g90",7)):
    g=L("img/im-%03d.png"%i); g=np.asarray(Image.fromarray(g.astype(np.uint8)).resize((420,120),Image.LANCZOS),np.float32)
    save(stretch(g,1,99),k+".jpg",90); man[k]=dict(file=k+".jpg",w=420,h=120)
# real blank-paper grain tile, native scale, zero mean -> for the "add grain" layer
gt=L("img/im-%03d.png"%6); gt=np.asarray(Image.fromarray(gt.astype(np.uint8)).resize((420,120),Image.LANCZOS),np.float32)
gt=gt-gt.mean(); gt=gt/gt.std()*16.8
save(gt+128,"grain.jpg",92); man['grain']=dict(file="grain.jpg",w=420,h=120,sd=16.8)
man['glyphs']=dict(file="glyphs.jpg",cell=C,letters=AL)
Image.open("img/glyphs.jpg").save("site/out/ramey-memo/a/glyphs.jpg",quality=88)
man['slots']={'word7':[4193.5,4309.5,4423.9,4535.1,4651.1,4767.3,4882.6],'word5':[5893.2,6004.5,6116.1,6231.4,6345.5],'fort':[3483.3,3597.2,3709.1,3821.3]}
man['line3_words']=[dict(w='AT',x=[3135.9,3250.6]),dict(w='FORT',x=[3483.3,3597.2,3709.1,3821.3]),dict(w='WORTH',x=[4054.6,4168.1,4281.4,4391.2,4505.1]),dict(w='TEX',x=[4849.3,4964.3,5076.3])]
json.dump(man,open("site_assets.json","w"))
for k,v in man.items():
    if isinstance(v,dict) and 'file' in v: print(k,v['file'],os.path.getsize("site/out/ramey-memo/a/"+v['file'])//1024,"KB",v.get('w'),v.get('h'))

# ---- the photograph itself (UTA item 10000207, CC BY-NC 4.0, supplied by the site owner) ----
ph=Image.open("img/ramey_photo.jpg").convert("L")
PW,PH=ph.size
SX0,SY0,SX1,SY1=612,1170,778,1298          # the sheet in Ramey's hand, in source pixels
full=ph.resize((1000,round(1000*PH/PW)),Image.LANCZOS)
full.save("site/out/ramey-memo/a/photo.jpg",quality=84,optimize=True)
det=ph.crop((SX0,SY0,SX1,SY1)); det=det.resize((det.width*5,det.height*5),Image.LANCZOS)
det.save("site/out/ramey-memo/a/photodet.jpg",quality=88,optimize=True)
man['photo']=dict(file="photo.jpg",w=full.width,h=full.height,
                  mx=SX0/PW,my=SY0/PH,mw=(SX1-SX0)/PW,mh=(SY1-SY0)/PH,
                  src_w=PW,src_h=PH,sheet_px=SX1-SX0)
man['photodet']=dict(file="photodet.jpg",w=det.width,h=det.height)
json.dump(man,open("site_assets.json","w"))
print("photo",full.size,os.path.getsize("site/out/ramey-memo/a/photo.jpg")//1024,"KB")
print("photodet",det.size,os.path.getsize("site/out/ramey-memo/a/photodet.jpg")//1024,"KB")
print("marker frac",man['photo']['mx'],man['photo']['my'],man['photo']['mw'],man['photo']['mh'])
