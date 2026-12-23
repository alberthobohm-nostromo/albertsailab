import re,math,numpy as np
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ICON=re.search(r'rel="icon" href="([^"]*)"',open('/home/claude/ramey/site/src/landing.html').read()).group(1)
ADP='<em>A Different Perspective</em>'
SRC=dict(
 photo=('University of Texas at Arlington Libraries, Special Collections. (1947, July 8). <em>Brigadier General Roger Ramey (left) and Colonel Thomas J. DuBose</em> [Photograph record 10000207; Fort Worth Star-Telegram Collection, AR406-6 07/08/1947 2026 #1].','https://mavmatrix.uta.edu/specialcollections_startelegram1940s/35498'),
 scans=('University of Texas at Arlington Libraries. (n.d.). <em>Ramey memo high resolution microfiche scans</em> [23 TIFF files]. Retrieved December 17, 2026.','https://libraries.uta.edu/roswell/ramey-memo'),
 randle2022=('Randle, K. D. (2022). A grounded theory update on the Roswell UFO incident. <em>Journal of Scientific Exploration, 36</em>(2), 264–288.','https://doi.org/10.31275/20222635'),
 houran2002=('Houran, J., &amp; Randle, K. D. (2002). &ldquo;A message in a bottle:&rdquo; Confounds in deciphering the Ramey memo from the Roswell UFO case. <em>Journal of Scientific Exploration, 16</em>(1), 45–66.','https://hdl.handle.net/2440/3334'),
 filer=('Filer, G. (2000, March 27). <em>Filer&rsquo;s Files #12</em> [Newsletter, archived copy; carries the reading attributed to D. Burleson].','https://www.geocities.ws/marksrealm/roswell012.html'),
 randle2017=('Randle, K. D. (2017, October 29). Josh Gates, the Ramey memo and me. '+ADP+' [Blog].','https://kevinrandle.blogspot.com/2017/10/josh-gates-ramey-memo-and-meme.html'),
 usaf=('U.S. Air Force. (1994). <em>Report of Air Force research regarding the &ldquo;Roswell incident&rdquo;</em>.','https://www.nsa.gov/news-features/declassified-documents/ufo/assets/files/report_af_roswell.pdf'),
 gao=('U.S. General Accounting Office. (1995). <em>Government records: Results of a search for records concerning the 1947 crash near Roswell, New Mexico</em> (GAO/NSIAD-95-187).','https://www.govinfo.gov/content/pkg/GAOREPORTS-NSIAD-95-187/html/GAOREPORTS-NSIAD-95-187.htm'),
 fonts=('rand-projects. (2022). <em>teletypewriter-fonts</em> [Typefaces, SIL Open Font License; commit 462a864]. GitHub.','https://github.com/rand-projects/teletypewriter-fonts'),
 wordfreq=('Speer, R. (2022). <em>rspeer/wordfreq: v3.0</em> (Version 3.0.2) [Software]. Zenodo.','https://doi.org/10.5281/zenodo.7199437'),
 berg=('Berg-Kirkpatrick, T., Durrett, G., &amp; Klein, D. (2013). Unsupervised transcription of historical documents. <em>Proceedings of the 51st Annual Meeting of the ACL</em>, 207–217.','https://aclanthology.org/P13-1021/'),
 m28=('Teletype Model 28. (n.d.). In <em>Wikipedia</em>. Retrieved December 17, 2026.','https://en.wikipedia.org/wiki/Teletype_Model_28'),
 ttycorp=('Teletype Corporation. (n.d.). In <em>Wikipedia</em>. Retrieved December 17, 2026.','https://en.wikipedia.org/wiki/Teletype_Corporation'),
 roswellproof=('Rudiak, D. (n.d.). <em>Methodology in reading Ramey memo</em>. Roswell Proof. Retrieved December 18, 2026.','http://www.roswellproof.com/Methods.html'),
 rudiak2015=('Rudiak, D. (2015, September 29). Comments on K. D. Randle, &ldquo;Ramey memo update&rdquo;. '+ADP+' [Blog].','http://kevinrandle.blogspot.com/2015/09/ramey-memo-update.html'),
 rudiak2016=('Rudiak, D. (2016, April 27). Comment on K. D. Randle, &ldquo;Ramey memo update&rdquo;. '+ADP+' [Blog].','http://kevinrandle.blogspot.com/2016/04/ramey-memo-update.html'),
 mugan2015=('Mugan, A. (2015, October 29). Comment on K. D. Randle, &ldquo;Ramey memo and victims of the wreck&rdquo;. '+ADP+' [Blog].','http://kevinrandle.blogspot.com/2015/10/ramey-memo-and-victims-of-wreck.html'),
 astro=('<em>The Ramey document: Smoking gun or empty water pistol?</em> (n.d.). AstronomyUFO. Retrieved December 18, 2026. Source here for the accounts of McNeff and Fishbine, Estes, Belyea and Haines.','http://www.astronomyufo.com/UFO/Ramey.htm'))
DL=dict(plan=('downloads/analysis-plan-fixed-in-advance-english.md','plan'),results=('downloads/results-of-the-word-test.md','results'),json=('downloads/letter-probabilities-and-ranks.json','data'))
def footer(mark): return f'<footer class="neg"><div class="w"><a href="/" aria-label="Alberts AI Lab, front page">{mark}</a><span>Alberts AI Lab, by Albert Hobohm in Stockholm</span><span class="q">Analyses run with Claude, made by Anthropic</span></div></footer>'
f_=lambda n:f'{n:,}'
def ordi(n): return f_(n)+('th' if 10<n%100<14 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th'))
def pc(x): return '%.2f%%'%x if x<1 else '%.1f%%'%x if x<20 else '%.0f%%'%x
def gauge(S,n,p,s):
    N=S['dictionary_sizes'][str(n)]; a,b=(p-1)/N*100,(s-1)/N*100
    t=lambda x:'none' if x==0 else pc(x) if x<20 else '%.0f%%'%x
    return f'<div class="gauge" role="img" aria-label="Share of words that fit better: {t(a)} in the first version, {t(b)} in the second"><div class="bar"><u style="width:{max(a,0):.2f}%"></u></div><p><span>{"No word fits" if a==0 else t(a)+" fit"} better</span><span>all {f_(N)} words</span></p></div>'
lo=math.log10(.012); X=lambda p:(math.log10(max(p,.012))-lo)/(2-lo)*100
WH={'line 3':'line 3','line 2, word 1':'line 2','line 2, word 2':'line 2','line 2, word 4':'line 2','line 2, word 5':'line 2','line 2, word 10':'line 2'}
def chart(S):
    N=S['dictionary_sizes']; o=['<figure class="rc"><p class="key"><span><i class="m1"></i>first version, type as drawn</span><span><i class="m2"></i>second version, type adapted to the memo</span></p>']
    def axis(): 
        return '<div class="rr ax" aria-hidden="true"><span></span><div class="tr">'+''.join(f'<span style="left:{X(v):.2f}%">{l}</span>' for v,l in ((.1,'0.1%'),(1,'1%'),(5,'5%'),(20,'20%')))+'<span class="r" style="left:100%">100%</span></div><span></span></div>'
    def row(c,out):
        k=c['letters']; n=N[str(k)]; p=c['rank_primary']; s=c['rank_secondary']; m=''
        for v in (1,5,20): m+=f'<s style="left:{X(v):.2f}%"></s>'
        if p: m+=f'<i class="m1" style="left:{X(p/n*100):.2f}%" title="{c["word"]}, first version: {ordi(p)} of {f_(n)}"></i>'
        else: m+=f'<em style="left:0">{"no separate word found" if c["word"]=="TO" else "read as 12 letters"}</em>'
        m+=f'<i class="m2" style="left:{X(s/n*100):.2f}%" title="{c["word"]}, second version: {ordi(s)} of {f_(n)}"></i>'
        al=(f'{ordi(p)} and ' if p else 'not scored, and ')+f'{ordi(s)} of {f_(n)}'
        return f'<div class="rr"><span class="nm">{c["word"]}<small>{WH.get(c["where"],"")}</small></span><div class="tr" role="img" aria-label="{al}" style="--z:{X(20):.2f}%">{m}</div><span class="oc">{out}</span></div>'
    o.append(axis())
    o.append('<p class="rh">Words taken as known</p>')
    for c in S['controls']:
        if 'not pre' in c['where']: continue
        ok=c['rank_primary']/N[str(c['letters'])]<=.05; o.append(row(c,'top 5%' if ok else 'missed 5%'))
    o.append('<p class="rh">Readings proposed by others</p>')
    for c in S['candidates']: o.append(row(c,c['outcome'].lower()))
    o.append('<p class="rh">Words the software suggested itself</p>')
    for c in S['exploratory']: o.append(row(c,'not evidence'))
    o.append('<figcaption class="cap">Share of same-length words that fit the ink at least as well. Left is better, and the scale is logarithmic. The shaded part is outside the top 20%, where a word counts as contradicted if both marks land there.</figcaption></figure>')
    return ''.join(o)
def toplists(S):
    o=''; s=S['slots']['p6']; w=s['words']
    for v,t in (('primary','Type as drawn'),('secondary','Type adapted to the memo')):
        sc=np.array(s['sc'][v]); od=np.argsort(-sc,kind='stable')[:7]; k=int((sc>sc[w.index('WRECK')]).sum())+1
        o+=f'<div><h4>{t}</h4><ol>'+''.join(f'<li>{w[i]}<span>{sc[i]:.2f}</span></li>'.replace('-','–') for i in od)+f'<li class="gap">WRECK<span>{ordi(k)}</span></li></ol></div>'
    return o
def restable(S):
    N=S['dictionary_sizes']; r=''
    for g,L in (('Known',S['controls']),('Proposed',S['candidates']),('Suggested by the software',S['exploratory'])):
        for c in L:
            n=N[str(c['letters'])]; q=lambda x:f'{f_(x)}<span class="q"> ({pc(x/n*100)})</span>' if x else '<span class="q">not scored</span>'
            r+=f'<tr><th scope="row">{c["word"]}</th><td>{g}</td><td>{c["where"].replace(" (not pre-registered)", ", not named in advance")}</td><td>{f_(n)}</td><td>{q(c["rank_primary"])}</td><td>{q(c["rank_secondary"])}</td><td>{c.get("outcome","")}</td></tr>'
    return '<div class="tw"><table><thead><tr><th>Word</th><th>Role</th><th>Where</th><th>Dictionary</th><th>Primary rank</th><th>Secondary rank</th><th>Outcome</th></tr></thead><tbody>'+r+'</tbody></table></div>'
def svgt(x,y,s,a='start',fs=13,c='#6A5F54'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="{a}" fill="{c}" font-family="Ronzino,sans-serif">{s}</text>'
def spectrum(S):
    q=S['signal_ratio']; W,H=460,310; x0,x1,y0,y1=34,452,14,244
    x=lambda v:x0+(math.log10(v)-math.log10(.22))/(math.log10(11)-math.log10(.22))*(x1-x0); y=lambda v:y1-(v-.5)/3*(y1-y0)
    pa=lambda a:''.join(('M' if i==0 else 'L')+'%.1f,%.1f'%(x(q['cycles_per_letter'][i]),y(min(v,3.4))) for i,v in enumerate(a))
    o=f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Power in the rows of type divided by power in blank paper. It falls from about 2.4 for coarse detail to 1 at two cycles per letter and stays there."><rect x="{x(2):.1f}" y="{y0}" width="{x1-x(2):.1f}" height="{y1-y0}" fill="#E4D8C4"/>'
    for v in (1,2,3): o+=f'<path d="M{x0},{y(v):.1f}H{x1}" stroke="#1A1A1A" stroke-opacity="{.6 if v==1 else .16}" {"stroke-dasharray=\'5 4\'" if v==1 else ""}/>'+svgt(x0-9,y(v)+4.5,v,'end')
    for v in (.25,.5,1,2,5,10): o+=svgt(x(v),y1+18,v,'middle')
    for a in q['lines'].values(): o+=f'<path d="{pa(a)}" fill="none" stroke="#1A1A1A" stroke-opacity=".38" stroke-dasharray="3 3"/>'
    o+=f'<path d="{pa(q["mean"])}" fill="none" stroke="#1A1A1A" stroke-width="2.6"/>'
    for c,v in zip(q['cycles_per_letter'],q['mean']): o+=f'<circle cx="{x(c):.1f}" cy="{y(v):.1f}" r="4.2" fill="#1A1A1A"><title>{c} cycles per letter: ratio {v}</title></circle>'
    o+=svgt((x(2)+x1)/2,y0+20,'no text signal here','middle',13.5,'#1A1A1A')+svgt(x0+6,y(1)+18,'1 is blank paper')+svgt((x0+x1)/2,H-20,'Cycles per letter width, coarse to fine','middle')
    return o+'</svg>'
def calib(S):
    W,H=340,310; x0,x1,y0,y1=44,330,14,254; x=lambda v:x0+v*(x1-x0); y=lambda v:y1-v*(y1-y0); mid=[.15,.4,.6,.8,.95]
    o=f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="How often the software was right against how sure it said it was. On planted text the two nearly match.">'
    for v in (0,.5,1): o+=f'<path d="M{x0},{y(v):.1f}H{x1}" stroke="#1A1A1A" stroke-opacity=".16"/>'+svgt(x0-8,y(v)+4.5,'%d%%'%(v*100),'end')+svgt(x(v),y1+18,'%d%%'%(v*100),'middle' if v<1 else 'end')
    o+=f'<path d="M{x(0)},{y(0)}L{x(1)},{y(1)}" stroke="#1A1A1A" stroke-opacity=".6" stroke-dasharray="5 4"/>'
    p=[(x(m),y(c['hit_rate'])) for m,c in zip(mid,S['calibration'])]
    o+='<path d="'+''.join(('M' if i==0 else 'L')+'%.1f,%.1f'%q for i,q in enumerate(p))+'" fill="none" stroke="#1A1A1A" stroke-width="2.6"/>'
    for (a,b),c in zip(p,S['calibration']): o+=f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.6" fill="#1A1A1A"><title>Claimed {c["confidence_bin"]}: right {round(c["hit_rate"]*100)}% of {c["n"]}</title></circle>'
    return o+svgt(x0+8,y0+16,'dashed: perfectly honest')+svgt((x0+x1)/2,H-16,'How sure the software said it was','middle')+'</svg>'
def bars(rows,key): return '<div class="bars">'+''.join(f'<div><p>{t}</p>'+''.join(f'<div class="b {c}"><u style="--v:{v}"></u><span>{l}</span></div>' for v,c,l in vs)+'</div>' for t,vs in rows)+'</div>'+key
def lettersbar(S): return bars([(r['condition'],[(r['top1_pct'],'','%d%% first guess'%round(r['top1_pct'])),(r['top3_pct'],'o','%d%% in top three'%round(r['top3_pct']))]) for r in S['blind_letter_test']],'')
def wordsbar(S):
    T=S['synthetic_word_test']; k=list(T)
    return bars([(l,[(T[k[0]][f],'','%d%% Courier'%T[k[0]][f]),(T[k[1]][f],'o','%d%% DejaVu Bold'%T[k[1]][f])]) for f,l in (('top1','True word in the top 1%'),('top5','True word in the top 5%'),('worse20','True word outside the top 20%'))],'')
def known(S):
    o='<div class="kn">'
    for w in S['line3']:
        o+='<div class="kw" style="flex:%d"><div class="ks">'%len(w['word'])
        for c,r in zip(w['word'],w['P']):
            t=sorted(((p,A[i]) for i,p in enumerate(r)),reverse=True)[:3]
            o+=f'<div class="kc" title="{c}: '+', '.join(f'{q} {p*100:.0f}%' for p,q in t)+'">'+''.join(f'<span class="{"t" if q==c else ""}" style="font-size:{max(13,p*118):.0f}px">{q}</span>' for p,q in t[::-1])+f'<b>{c}</b></div>'
        o+=f'</div><p>{ordi(w["rank"])} of {f_(w["of"])}</p></div>'
    return o+'</div>'
def grainmarks(S): return ''.join(f'<ellipse cx="{q[0]}" cy="{q[1]}" rx="9" ry="9" fill="none" stroke="#F7F1E8" stroke-width="2" vector-effect="non-scaling-stroke"/>' for q in S['grain']['patch']['pts'])
BLOCKS=dict(grainmarks=grainmarks,chart=chart,toplists=toplists,restable=restable,spectrum=spectrum,calib=calib,lettersbar=lettersbar,wordsbar=wordsbar,known=known)
