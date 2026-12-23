"""New Mexico and Texas in Albers equal-area conic, on paper. Two sizes: wide, and one with larger type for phones."""
import json, math
F={f['properties']['name']:f['geometry'] for f in json.load(open('/tmp/us-states.json'))['features']}
P1,P2=math.radians(29.5),math.radians(45.5); n=.5*(math.sin(P1)+math.sin(P2)); C=math.cos(P1)**2+2*n*math.sin(P1)
r0=math.sqrt(C-2*n*math.sin(math.radians(23)))/n
def alb(lo,la):
    th=n*(math.radians(lo)+math.radians(100)); r=math.sqrt(C-2*n*math.sin(math.radians(la)))/n
    return r*math.sin(th), r0-r*math.cos(th)
PT=dict(ranch=(-105.50,33.95),ros=(-104.53,33.30),fw=(-97.44,32.77))
def make(cls,W,H,fs,view,full):
    cs=[alb(lo,la) for lo in view[0::2] for la in view[1::2]]
    x0,x1=min(c[0] for c in cs),max(c[0] for c in cs); y0,y1=min(c[1] for c in cs),max(c[1] for c in cs)
    S=max(W/(x1-x0),H/(y1-y0)); ox=(W-(x1-x0)*S)/2; oy=(H-(y1-y0)*S)/2
    P=lambda lo,la:((alb(lo,la)[0]-x0)*S+ox,H-((alb(lo,la)[1]-y0)*S+oy))   # north is up
    def path(g):
        polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        return ''.join(''.join(('M' if i==0 else 'L')+'%.1f,%.1f'%P(*q[:2]) for i,q in enumerate(p[0]))+'Z' for p in polys)
    o=['<svg class="%s" viewBox="0 0 %d %d" role="img" aria-label="Map of New Mexico and Texas. The Foster ranch lies about 120 kilometres north-west of Roswell; Fort Worth, where the photograph was taken, is about 670 kilometres east of Roswell.">'%(cls,W,H),'<rect width="%d" height="%d" fill="#E4D8C4"/>'%(W,H)]
    for s in ['Arizona','Colorado','Oklahoma','Kansas','Arkansas','Louisiana','Utah']: o.append('<path d="%s" fill="none" stroke="#1A1A1A" stroke-opacity=".22"/>'%path(F[s]))
    for s in ['Texas','New Mexico']: o.append('<path d="%s" fill="#F7F1E8" stroke="#1A1A1A" stroke-width="1.3"/>'%path(F[s]))
    t=lambda x,y,s,a='start',z=1,c='#1A1A1A',f='Ronzino,sans-serif':o.append('<text x="%.1f" y="%.1f" font-size="%.1f" text-anchor="%s" fill="%s" font-family="%s">%s</text>'%(x,y,fs*z,a,c,f,s))
    ser='Season Mix,Georgia,serif'
    x,y=P(-106.4,35.3); t(x,y,'New Mexico','middle',1.25,'#6A5F54',ser); x,y=P(-99.6,30.7); t(x,y,'Texas','middle',1.25,'#6A5F54',ser)
    a,b,c=P(*PT['ranch']),P(*PT['ros']),P(*PT['fw'])
    mx,my=(b[0]+c[0])/2,(b[1]+c[1])/2-abs(c[0]-b[0])*.2
    o.append('<path d="M%.1f,%.1fL%.1f,%.1f" stroke="#1A1A1A" stroke-width="1.5" stroke-dasharray="3 4"/>'%(a+b))
    o.append('<path d="M%.1f,%.1fQ%.1f,%.1f %.1f,%.1f" fill="none" stroke="#1A1A1A" stroke-width="2.2"/>'%(b+(mx,my)+c))
    t(.25*b[0]+.5*mx+.25*c[0],.25*b[1]+.5*my+.25*c[1]-fs*.7,'about 670 km','middle',.95)
    for q,r in ((a,4.5),(b,4.5)): o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#1A1A1A"/>'%(q+(r,)))
    o.append('<rect x="%.1f" y="%.1f" width="11" height="11" fill="#1A1A1A"/>'%(c[0]-5.5,c[1]-5.5))
    t(a[0]-fs*.7,a[1]+fs*.1,'Foster ranch','end'); t(b[0]-fs*.6,b[1]+fs*1.0,'Roswell','end')
    if full: t(c[0]+fs*.8,c[1]-fs*.05,'Fort Worth'); t(c[0]+fs*.8,c[1]+fs*1.1,'the photograph','start',.9,'#6A5F54')
    else: t(c[0]+4,c[1]+fs*1.5,'Fort Worth','middle')
    q=P(-103,28.2) if full else P(-108.6,28.6); d=P(-103+200/(111.32*math.cos(math.radians(28.4))),28.2)[0]-P(-103,28.2)[0]
    by=H-fs*1.4; bx=fs*1.2
    o.append('<path d="M%.1f,%.1fh%.1f" stroke="#1A1A1A" stroke-width="2"/>'%(bx,by,d)); t(bx+d+fs*.5,by+fs*.33,'200 km','start',.9)
    return ''.join(o)+'</svg>'
def both(): return make('md',760,470,15.5,(-109.6,28.4,-93.6,36.6),True)+make('mm',420,300,13.5,(-109.4,28.6,-93.4,36.6),False)
