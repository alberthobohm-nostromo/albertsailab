import json,os,re,shutil,base64,hashlib,math,zipfile,datetime
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d
import mapsvg, parts
R='/home/claude/ramey/'; OLD=R+'site/out/'; OUT=R+'site2/out/'; SRC=R+'site2/src/'
if os.path.isdir(OUT): shutil.rmtree(OUT)
for d in ('ramey-memo/a','ramey-memo/working','ramey-memo/downloads','brand','og'): os.makedirs(OUT+d)
S=json.load(open(R+'site_data.json')); AS=json.load(open(R+'site_assets.json')); rd=lambda f:open(SRC+f).read()
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# ---------- images ----------
for f in ('word7.jpg','word5.jpg','fort.jpg','line3.jpg','line2.jpg','glyphs.jpg','grain.jpg','g55.jpg','g70.jpg','g90.jpg','photo.jpg'): shutil.copy(OLD+'ramey-memo/a/'+f,OUT+'ramey-memo/a/'+f)
Image.open(R+'img/ramey_photo.jpg').convert('L').crop((330,430,1230,1430)).save(OUT+'ramey-memo/a/hero.jpg',quality=84,optimize=True,progressive=True)
CY0=95
sh=Image.open(R+'img/im-000.png').convert('L'); a=np.asarray(sh,np.float32); p0,p1=np.percentile(a,[.5,99.5]); sh=Image.fromarray(np.clip((a-p0)/(p1-p0)*255,0,255).astype('uint8'))
sh.crop((0,CY0,1800,CY0+560)).save(OUT+'ramey-memo/a/sheet-crop.jpg',quality=80,optimize=True,progressive=True)
ct=np.asarray(Image.open(R+'img/im-004.png').convert('L'),np.float32); Image.fromarray(ct.astype('uint8')).resize((2000,467),Image.LANCZOS).save(OUT+'ramey-memo/a/contact.jpg',quality=82,optimize=True)
g=Image.open(R+'img/glyphs.jpg').convert('L'); C=224   # the alphabet as this photograph renders it, dark on paper
for k,(i,j) in enumerate(((0,13),(13,26))):
    s=np.asarray(g.crop((i*C,0,j*C,C)),np.float32)/255; c=np.array([247,241,232])[None,None]*(1-s[...,None]*.86)+np.array([26,26,26])[None,None]*s[...,None]*.86
    Image.fromarray(c.astype('uint8')).resize((13*96,96),Image.LANCZOS).save(OUT+'ramey-memo/a/alphabet%d.png'%(k+1),optimize=True)
# ---------- terrain: darkness of line 2, slow shading removed, smoothed at letter-stroke scale ----------
L=np.asarray(Image.open(OLD+'ramey-memo/a/line2.jpg').convert('L'),np.float32); X0,WW=3560,5300
z=255-L; z=gaussian_filter(z,(14,20)); base=gaussian_filter1d(z.mean(0),700)[None]; z=z-base
rows,cols=44,760; ry=np.linspace(3,164,rows).round().astype(int); rx=np.linspace(0,WW-1,cols).round().astype(int); z=z[ry][:,rx]
lo,hi=np.percentile(z,[14,99.8]); z=np.clip((z-lo)/(hi-lo),0,1)**1.15
T=dict(x0=X0,w=WW,rows=rows,cols=cols,b64=base64.b64encode((z*255).astype('uint8').tobytes()).decode())
terrain=rd('terrain.js').replace('/*__TERRAIN__*/null',json.dumps(T))
# ---------- where line 2 runs on the sheet ----------
tr=json.load(open(R+'ov/tracks.json'))['L2']; tx=np.array([t[0] for t in tr],float); ty=gaussian_filter1d(np.array([t[1] for t in tr],float),2.2)-7-CY0
bx=np.linspace(X0*1800/10500,(X0+WW)*1800/10500,24); by=np.interp(bx,tx,ty); hh=17
band='M'+'L'.join('%.0f,%.1f'%(x,y-hh) for x,y in zip(bx,by))+'L'+'L'.join('%.0f,%.1f'%(x,y+hh) for x,y in zip(bx[::-1],by[::-1]))+'Z'
# ---------- the line, word by word ----------
run={r['n']:r for r in []}; sec=[r for r in S['line2_word_runs']['secondary'] if 3700<r['x0']<8600]
def xs(r): return [round(float(v),1) for v in np.linspace(r['x0'],r['x1'],r['n'])]
K='Taken as known. '
line=[('THE','c','THE',K+'29 of 3,553 three-letter words fit better, and 30 in the second version. Short common words like this one are how the test checks itself.'),
 ('VICTIMS','ok','VICTIMS fits','93 of 8,762 seven-letter words fit better, and 37 in the second version: top 5% both times, which the rules call compatible. VIEWING passes the same way with 131 and 111.'),
 ('OF','c','OF',K+'No other two-letter word fits better in the first version, and two do in the second.'),
 ('THE','c','THE',K+'48 of 3,553 words fit better, and 79 in the second version.'),
 ('WRECK','no','WRECK does not fit','6,227 of 6,647 five-letter words fit better, and 5,202 in the second version. Outside the top 20% both times, which the rules call contradicted.'),
 ('YOU','no','YOU does not fit','1,903 of 3,553 three-letter words fit better, and 1,260 in the second version. Contradicted, like the word before it.'),
 ('FORWARDED','un','FORWARDED is undecided','The first version sees no gap here and reads one run of twelve letters. The second finds nine letters, and only 32 of 6,260 words fit better.'),
 ('TO','un','TO is undecided','The first version finds no separate word. In the second, 167 of 614 two-letter words fit better.'),
 ('THE','c','THE',K+'42 of 3,553 words fit better, and 17 in the second version.')]
assert [len(l[0]) for l in line]==[r['n'] for r in sec],[r['n'] for r in sec]
sl=lambda k:dict(x0=AS[k]['x0'],w=AS[k]['w'],h=AS[k]['h'],s=AS['slots'][k])
core=dict(line=[dict(w=w,k=k,h=h,t=t,x=xs(r)) for (w,k,h,t),r in zip(line,sec)],bandy=[[round(float(x)),round(float(y+hh),1)] for x,y in zip(bx,by)],
 line3=[dict(word=w['word'],x=[round(v,1) for v in w['x']],P=[[round(v,4) for v in r] for r in w['P']]) for w in S['line3']],l3x0=AS['line3']['x0'],
 **{'as':{'word7':sl('word7'),'word5':sl('word5'),'fort':sl('fort')}},slots={'word7':{'LP':S['slots']['p3']['LP']},'word5':{'LP':S['slots']['p6']['LP']},'fort':{'LP':S['slots']['fort']['LP']}},
 sizes=S['dictionary_sizes'],named=['VICTIMS','VIEWING','REMAINS','WRECK'],own=['MAJOR','FINDING'])
json.dump({str(n):{'w':S['slots'][k]['words'],'sc':S['slots'][k]['sc']} for n,k in ((7,'p3'),(5,'p6'),(4,'fort'))},open(OUT+'ramey-memo/words.json','w'),separators=(',',':'))
# ---------- assembling pages ----------
site='https://albertsailab.com'; v=hashlib.md5((rd('site.css')).encode()).hexdigest()[:8]
os.makedirs(OUT+'assets'); open(OUT+'assets/site.css','w').write(rd('site.css'))
mark=re.sub(r'<\?xml.*?\?>','',open(R+'site/brand/ahp-asterism.svg').read()).replace('<svg','<svg aria-hidden="true"',1)
def head(title,desc,url,img,alt,typ='article',otitle=None):
    e=lambda s:s.replace('"','&quot;'); ot=otitle or title
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{site}{url}">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="Alberts AI Lab">
<meta property="og:title" content="{e(ot)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{site}{url}">
<meta property="og:image" content="{site}/og/{img}">
<meta property="og:image:secure_url" content="{site}/og/{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(ot)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{site}/og/{img}">
<meta name="twitter:image:alt" content="{e(alt)}">
<link rel="image_src" href="{site}/og/{img}">
<link rel="icon" href="{parts.ICON}">
<link rel="preload" href="/brand/seasonmix-medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/brand/ronzino-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={v}">'''
def cites(h,rel=''):
    order=[]
    def f(m):
        o=[]
        for k in m.group(1).split(','):
            if k in parts.DL: o.append(f'<a href="{rel}{parts.DL[k][0]}">{parts.DL[k][1]}</a>'); continue
            assert k in parts.SRC,k
            if k not in order: order.append(k)
            o.append(f'<a href="#s-{k}">{order.index(k)+1}</a>')
        return '<span class="ref">['+', '.join(o)+']</span>'
    h=re.sub(r'\{\{c:([a-z0-9,]+)\}\}',f,h)
    li=''.join(f'<li id="s-{k}"><span>{i+1}</span><span>{parts.SRC[k][0]} <a href="{parts.SRC[k][1]}" rel="noopener">{parts.SRC[k][1]}</a></span></li>' for i,k in enumerate(order))
    return h.replace('{{sources}}',f'<ol class="src">{li}</ol>')
def page(f,out,hd,name,depth):
    h=rd(f); h=h.replace('{{head}}',hd)
    h=h.replace('{{css:%s}}'%name,rd(name+'.css') if os.path.exists(SRC+name+'.css') else '').replace('{{css:chart}}',rd('chart.css'))
    h=h.replace('{{js:%s}}'%name,rd(name+'.js') if os.path.exists(SRC+name+'.js') else '').replace('{{terrainjs}}',terrain).replace('/*__CORE__*/null',json.dumps(core,separators=(',',':')))
    h=h.replace('{{mark}}',mark).replace('{{band}}',band).replace('{{footer}}',parts.footer(mark))
    if '{{map}}' in h: h=h.replace('{{map}}',mapsvg.both())
    h=re.sub(r'\{\{gauge:(\d),(\d+),(\d+)\}\}',lambda m:parts.gauge(S,*map(int,m.groups())),h)
    for k,fn in parts.BLOCKS.items():
        if '{{%s}}'%k in h: h=h.replace('{{%s}}'%k,fn(S))
    h=cites(h,'../' if depth==2 else ''); left=re.findall(r'\{\{[^}]*\}\}',h); assert not left,left
    open(OUT+out,'w').write(h); return h
rt='What the grain allows: the Ramey memo, tested'
rdsc='In July 1947 a general was photographed holding a typed message. One reading contains the words “the victims of the wreck”. VICTIMS fits the ink. WRECK does not. Every word can be tested on the page.'
ralt='Left: General Ramey in July 1947 with a small sheet of paper outlined in his hand. Right: the same sheet enlarged, rows of blurred type with one line outlined.'
page('landing.html','index.html',head('Alberts AI Lab','Hard questions worked through with AI and published with the data, the code and the rules they were judged by.','/','lab-2.jpg','A line of blurred 1947 type drawn as a landscape of fine ridges, with the words Alberts AI Lab.','website'),'landing',0)
page('ramey.html','ramey-memo/index.html',head(rt,rdsc,'/ramey-memo/','ramey-memo-2.jpg',ralt),'ramey',1)
page('working.html','ramey-memo/working/index.html',head('The working: how the Ramey memo was tested','Method, checks, every result, earlier work, corrections, code and data behind “What the grain allows”.','/ramey-memo/working/','ramey-memo-2.jpg',ralt),'working',2)
# ---------- static files ----------
for f in os.listdir(R+'site/brand'): shutil.copy(R+'site/brand/'+f,OUT+'brand/'+f)
for f in os.listdir(OLD+'ramey-memo/downloads'): shutil.copy(OLD+'ramey-memo/downloads/'+f,OUT+'ramey-memo/downloads/'+f)
shutil.copy(R+'site2/added-checks-2026-12-23.py',OUT+'ramey-memo/downloads/')
for f in os.listdir(R+'site2/og'): shutil.copy(R+'site2/og/'+f,OUT+'og/'+f)
open(OUT+'robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n'%site)
open(OUT+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{site}{u}</loc></url>' for u in ('/','/ramey-memo/','/ramey-memo/working/'))+'</urlset>\n')
open(OUT+'.htaccess','w').write(open(OLD+'.htaccess').read())
for r,_,fs in os.walk(OUT):
    for f in fs: os.chmod(os.path.join(r,f),0o644)
for f in ('index.html','ramey-memo/index.html','ramey-memo/working/index.html','ramey-memo/words.json'): print(f,os.path.getsize(OUT+f)//1024,'KB')
print('total',sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(OUT) for f in fs)//1024,'KB')
