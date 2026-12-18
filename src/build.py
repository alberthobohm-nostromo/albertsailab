import json, os, shutil, zipfile, numpy as np
from PIL import Image
S=json.load(open('site_data.json')); AS=json.load(open('site_assets.json'))
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
core={k:S[k] for k in ['grain','signal_ratio','blind_letter_test','calibration','synthetic_word_test','line2_word_runs','dictionary_sizes','controls','candidates','exploratory']}
core['slots']={k:{'LP':S['slots'][k]['LP']} for k in ('p3','p6')}
core['line3']=[]
for w in S['line3']:
    best=''.join(A[int(np.argmax(r))] for r in w['P'])
    core['line3'].append(dict(word=w['word'],P=[[round(x,4) for x in r] for r in w['P']],x=w['x'],rank=w['rank'],of=w['of'],best=best))
core['sources']=[
 ("University of Texas at Arlington Libraries, Special Collections. (1947, July 8). <em>Brigadier General Roger Ramey (left) and Colonel Thomas J. DuBose</em> [Photograph record 10000207; Fort Worth Star-Telegram Collection, AR406-6 07/08/1947 2026 #1].","https://mavmatrix.uta.edu/specialcollections_startelegram1940s/35498"),
 ("University of Texas at Arlington Libraries. (n.d.). <em>Ramey memo high resolution microfiche scans</em> [23 TIFF files]. Retrieved December 17, 2026.","https://libraries.uta.edu/roswell/ramey-memo"),
 ("Randle, K. D. (2022). A grounded theory update on the Roswell UFO incident. <em>Journal of Scientific Exploration, 36</em>(2), 264–288.","https://doi.org/10.31275/20222635"),
 ("Houran, J., &amp; Randle, K. D. (2002). &ldquo;A message in a bottle:&rdquo; Confounds in deciphering the Ramey memo from the Roswell UFO case. <em>Journal of Scientific Exploration, 16</em>(1), 45–66.","https://hdl.handle.net/2440/3334"),
 ("Filer, G. (2000, March 27). <em>Filer&rsquo;s Files #12</em> [Newsletter, archived copy; carries the reading attributed to D. Burleson].","https://www.geocities.ws/marksrealm/roswell012.html"),
 ("Randle, K. D. (2017, October 29). Josh Gates, the Ramey memo and me. <em>A Different Perspective</em> [Blog].","https://kevinrandle.blogspot.com/2017/10/josh-gates-ramey-memo-and-meme.html"),
 ("U.S. Air Force. (1994). <em>Report of Air Force research regarding the &ldquo;Roswell incident&rdquo;</em>.","https://www.nsa.gov/news-features/declassified-documents/ufo/assets/files/report_af_roswell.pdf"),
 ("U.S. General Accounting Office. (1995). <em>Government records: Results of a search for records concerning the 1947 crash near Roswell, New Mexico</em> (GAO/NSIAD-95-187).","https://www.govinfo.gov/content/pkg/GAOREPORTS-NSIAD-95-187/html/GAOREPORTS-NSIAD-95-187.htm"),
 ("rand-projects. (2022). <em>teletypewriter-fonts</em> [Typefaces, SIL Open Font License; commit 462a864]. GitHub.","https://github.com/rand-projects/teletypewriter-fonts"),
 ("Speer, R. (2022). <em>rspeer/wordfreq: v3.0</em> (Version 3.0.2) [Software]. Zenodo.","https://doi.org/10.5281/zenodo.7199437"),
 ("Berg-Kirkpatrick, T., Durrett, G., &amp; Klein, D. (2013). Unsupervised transcription of historical documents. <em>Proceedings of the 51st Annual Meeting of the ACL</em>, 207–217.","https://aclanthology.org/P13-1021/"),
 ("Teletype Model 28. (n.d.). In <em>Wikipedia</em>. Retrieved December 17, 2026.","https://en.wikipedia.org/wiki/Teletype_Model_28"),
 ("Teletype Corporation. (n.d.). In <em>Wikipedia</em>. Retrieved December 17, 2026.","https://en.wikipedia.org/wiki/Teletype_Corporation"),
 ("Vesuvius Challenge. (2024, February 5). <em>Vesuvius Challenge 2023 Grand Prize awarded: We can read the scrolls!</em>","https://scrollprize.org/grandprize"),
 ("Rudiak, D. (n.d.). <em>Roswell proof &mdash; Ramey memo</em>. Retrieved December 18, 2026.","http://www.roswellproof.com/"),
 ("Randle, K. D. (2016, April 24). Ramey memo update. <em>A Different Perspective</em> [Blog]. Cross-correlation results described by D. Rudiak in a comment of 27 April 2016.","http://kevinrandle.blogspot.com/2016/04/ramey-memo-update.html"),
 ("<em>The Ramey document: Smoking gun or empty water pistol?</em> (n.d.). AstronomyUFO. Retrieved December 18, 2026. A critical review; the source used here for the accounts of McNeff and Fishbine (<em>Minnesota MUFON Journal</em>, 2003), Estes, Belyea and Haines.","http://www.astronomyufo.com/UFO/Ramey.htm")]
core['sources']=[dict(t=t,u=u) for t,u in core['sources']]
os.makedirs('site/out/ramey-memo/downloads',exist_ok=True)
words={}
for n,k in ((7,'p3'),(5,'p6')):
    words[str(n)]={'w':S['slots'][k]['words'],'sc':S['slots'][k]['sc']}
json.dump(words,open('site/out/ramey-memo/words.json','w'),separators=(',',':'))
# pixelated single-letter cell for the zoom
im=Image.open('site/out/ramey-memo/a/word7.jpg').convert('L')
I=AS['word7']; lx=int(AS['slots']['word7'][4]-I['x0'])
im.crop((lx-72,int(I['cy'])-88,lx+72,int(I['cy'])+88)).save('site/out/ramey-memo/a/cell.png')
html=open('site/src/index.html').read()
html=html.replace('/*__CORE__*/null',json.dumps(core,separators=(',',':'))).replace('/*__ASSETS__*/null',json.dumps(AS,separators=(',',':')))
open('site/out/ramey-memo/index.html','w').write(html)
open('site/out/index.html','w').write(open('site/src/landing.html').read())
if os.path.isdir('site/out/brand'): shutil.rmtree('site/out/brand')
shutil.copytree('site/brand','site/out/brand')
if os.path.isdir('site/out/og'): shutil.rmtree('site/out/og')
shutil.copytree('site/og','site/out/og')
open('site/out/.htaccess','w').write("""AddType application/json .json
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/jpeg "access plus 30 days"
ExpiresByType image/png "access plus 30 days"
ExpiresByType application/json "access plus 1 days"
</IfModule>
""")
T='/tmp/pdfdetach.qem0csl4/'
for a,b in [('1_01_Analysis_plan_fixed_in_advance_-_Swedish_original.md','analysis-plan-fixed-in-advance-swedish-original.md'),('2_02_Analysis_plan_fixed_in_advance_-_English_translation.md','analysis-plan-fixed-in-advance-english.md'),('3_03_Results_of_the_word_test_-_English.md','results-of-the-word-test.md'),('4_04_Letter_probabilities_and_ranks.json','letter-probabilities-and-ranks.json'),('5_05_Analysis_code.zip','analysis-code.zip')]:
    shutil.copy(T+a,'site/out/ramey-memo/downloads/'+b)
shutil.copy('/mnt/user-data/uploads/b6c0e798-What_the_grain_allows_-_Ramey_memo_analysis_2026-12-17.pdf','site/out/ramey-memo/downloads/What-the-grain-allows-Ramey-memo-analysis-2026-12-17.pdf')
for r,_,fs in os.walk('site/out'):
    for f in fs: os.chmod(os.path.join(r,f),0o644)
with zipfile.ZipFile('site/albertsailab-site.zip','w',zipfile.ZIP_DEFLATED) as z:
    for r,_,fs in os.walk('site/out'):
        for f in fs:
            q=os.path.join(r,f); z.write(q,os.path.relpath(q,'site/out'))
print('landing',os.path.getsize('site/out/index.html')//1024,'KB  analysis',os.path.getsize('site/out/ramey-memo/index.html')//1024,'KB  words',os.path.getsize('site/out/ramey-memo/words.json')//1024,'KB  zip',os.path.getsize('site/albertsailab-site.zip')//1024,'KB')
