import json, math
d=json.load(open('/tmp/us-states.json'))
F={f['properties']['name']:f['geometry'] for f in d['features']}

# ---- Albers equal-area conic, USA standard parallels ----
LAT0,LON0=math.radians(23.0),math.radians(-100.0)
P1,P2=math.radians(29.5),math.radians(45.5)
n=0.5*(math.sin(P1)+math.sin(P2))
C=math.cos(P1)**2+2*n*math.sin(P1)
r0=math.sqrt(C-2*n*math.sin(LAT0))/n
def albers(lon,lat):
    lo,la=math.radians(lon),math.radians(lat)
    th=n*(lo-LON0); r=math.sqrt(C-2*n*math.sin(la))/n
    return (r*math.sin(th), r0-r*math.cos(th))

def rings(geom):
    if geom['type']=='Polygon': return [geom['coordinates'][0]]
    out=[]
    for poly in geom['coordinates']: out.append(poly[0])
    return out

MAIN=['Texas','New Mexico']
CTX=['Arizona','Colorado','Oklahoma','Kansas','Arkansas','Louisiana']
PTS={'ranch':(-105.50,33.95),'roswell':(-104.53,33.30),'fortworth':(-97.44,32.77)}

# ---- fit the view to Texas + New Mexico with margin ----
corners=[albers(lo,la) for lo,la in [(-110.5,26.2),(-110.5,37.6),(-92.8,26.2),(-92.8,37.6)]]
x0=min(c[0] for c in corners); x1=max(c[0] for c in corners)
y0=min(c[1] for c in corners); y1=max(c[1] for c in corners)
W,H=980,640
sx=W/(x1-x0); sy=H/(y1-y0); S=min(sx,sy)
ox=(W-(x1-x0)*S)/2; oy=(H-(y1-y0)*S)/2
def P(lon,lat):
    x,y=albers(lon,lat)
    return ((x-x0)*S+ox, (y-y0)*S+oy)
def path(geom,step=1):
    out=[]
    for ring in rings(geom):
        pts=ring[::step]
        if pts[-1]!=ring[-1]: pts=pts+[ring[-1]]
        dd=' '.join(('M' if i==0 else 'L')+'%.1f,%.1f'%P(lon,lat) for i,(lon,lat) in enumerate(pts))
        out.append(dd+'Z')
    return ' '.join(out)

# ---- scale bar: 200 km along the central latitude ----
ax,ay=P(-100,32.0); bx,by=P(-100+200/(111.32*math.cos(math.radians(32.0))),32.0)
bar=abs(bx-ax)

def pt(k): return P(*PTS[k])
rx,ry=pt('ranch'); wx,wy=pt('roswell'); fx,fy=pt('fortworth')
mx,my=(wx+fx)/2,(wy+fy)/2
cx,cy=mx,my-abs(fx-wx)*0.22          # arc control point, bowed north

S_=[]
A=S_.append
A('<svg viewBox="0 0 %d %d" role="img" aria-label="Map of New Mexico and Texas on 8 July 1947: the Foster ranch debris field in south-east New Mexico, Roswell Army Air Field about 120 kilometres south-east of it, and Fort Worth Army Air Field about 670 kilometres east in Texas, where the photograph was taken.">'%(W,H))
A('<rect width="%d" height="%d" fill="#1A1A1A"/>'%(W,H))
# graticule
for lon in range(-116,-88,4):
    p=[P(lon,la) for la in range(24,42)]
    A('<path d="%s" fill="none" stroke="#F7F1E8" stroke-opacity=".06" stroke-width="1"/>'%(' '.join(('M' if i==0 else 'L')+'%.1f,%.1f'%q for i,q in enumerate(p))))
for lat in range(24,42,3):
    p=[P(lo,lat) for lo in range(-116,-87)]
    A('<path d="%s" fill="none" stroke="#F7F1E8" stroke-opacity=".06" stroke-width="1"/>'%(' '.join(('M' if i==0 else 'L')+'%.1f,%.1f'%q for i,q in enumerate(p))))
# context states
for nm in CTX:
    A('<path d="%s" fill="#E4D8C4" fill-opacity=".04" stroke="#E4D8C4" stroke-opacity=".20" stroke-width="1"/>'%path(F[nm]))
# the two that matter
for nm in MAIN:
    A('<path d="%s" fill="#E4D8C4" fill-opacity=".09" stroke="#E4D8C4" stroke-opacity=".55" stroke-width="1.5"/>'%path(F[nm]))
# state names, placed in open country
for nm,(lo,la),sz in [('NEW MEXICO',(-106.2,34.9),13),('TEXAS',(-100.2,31.4),13),
                      ('ARIZONA',(-110.0,33.4),10.5),('OKLAHOMA',(-98.4,35.6),10.5)]:
    x,y=P(lo,la)
    op='.62' if nm in ('NEW MEXICO','TEXAS') else '.34'
    A('<text x="%.1f" y="%.1f" fill="#E4D8C4" fill-opacity="%s" font-size="%s" letter-spacing="3" text-anchor="middle" font-family="Ronzino,sans-serif">%s</text>'%(x,y,op,sz,nm))
# the 120 km hop, then the flight
A('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="#A79B87" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/>'%(rx,ry,wx,wy))
A('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="#F7F1E8" stroke-width="2.4" fill="none"/>'%(wx,wy,cx,cy,fx,fy))
# arc label, set on the arc's apex
apx,apy=0.25*wx+0.5*cx+0.25*fx, 0.25*wy+0.5*cy+0.25*fy
A('<text x="%.1f" y="%.1f" fill="#F7F1E8" font-size="14" text-anchor="middle" font-family="Ronzino,sans-serif">flown 8 July 1947 &#183; about 670 km</text>'%(apx,apy-14))
# 120 km tick
A('<text x="%.1f" y="%.1f" fill="#A79B87" font-size="12" text-anchor="start" font-family="Ronzino,sans-serif">120 km</text>'%((rx+wx)/2+9,(ry+wy)/2+1))
# markers + labels, each pushed clear of the geometry
def mark(x,y,r,fill):
    A('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#1A1A1A" stroke-width="2"/>'%(x,y,r,fill))
def lab(x,y,t1,t2,anchor,dx,dy):
    A('<text x="%.1f" y="%.1f" fill="#F7F1E8" font-size="15" font-weight="500" text-anchor="%s" font-family="Ronzino,sans-serif">%s</text>'%(x+dx,y+dy,anchor,t1))
    A('<text x="%.1f" y="%.1f" fill="#A79B87" font-size="12.5" text-anchor="%s" font-family="Ronzino,sans-serif">%s</text>'%(x+dx,y+dy+16,anchor,t2))
A('<path d="M%.1f,%.1f l-14,-34 h-12" stroke="#A79B87" stroke-width="1.2" fill="none"/>'%(rx,ry))
mark(rx,ry,4.5,'#E4D8C4');   lab(rx,ry,'Foster ranch','debris field (approx.)','end',-32,-38)
A('<path d="M%.1f,%.1f l-16,40 h-12" stroke="#A79B87" stroke-width="1.2" fill="none"/>'%(wx,wy))
mark(wx,wy,4.5,'#E4D8C4');   lab(wx,wy,'Roswell Army Air Field','509th Bomb Group','end',-32,44)
mark(fx,fy,6.5,'#F7F1E8');   lab(fx,fy,'Fort Worth Army Air Field','8th Air Force HQ &#8212; the photograph','start',15,-4)
# scale bar
sbx,sby=48,H-38
A('<path d="M%.1f,%.1f h%.1f M%.1f,%.1f v8 M%.1f,%.1f v8" stroke="#A79B87" stroke-width="1.6" fill="none"/>'%(sbx,sby,bar,sbx,sby-4,sbx+bar,sby-4))
A('<text x="%.1f" y="%.1f" fill="#A79B87" font-size="12" font-family="Ronzino,sans-serif">200 km</text>'%(sbx+bar+10,sby+4))
A('<text x="%d" y="%.1f" fill="#A79B87" font-size="12" text-anchor="end" font-family="Ronzino,sans-serif">Albers equal-area conic &#183; state outlines from US Census data</text>'%(W-40,sby+4))
A('</svg>')
svg=''.join(S_)
open('map.svg','w').write(svg)
print('map.svg', len(svg),'bytes  bar=%.1fpx'%bar)
