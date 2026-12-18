import json, numpy as np
from wordfreq import top_n_list
d=json.load(open('/tmp/pdfdetach.qem0csl4/4_04_Letter_probabilities_and_ranks.json'))
DICT={}
for w in top_n_list("en",60000):
    if w.isalpha() and w.isascii(): DICT.setdefault(len(w),[]).append(w.upper())
print({k:len(v) for k,v in sorted(DICT.items()) if k<10}, d['dictionary_sizes'])
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def LPm(P): return [[round(float(x),3) for x in r] for r in np.log(np.maximum(np.array(P),1e-6))]
def scores(P,words):
    lp=np.log(np.maximum(np.array(P),1e-6))
    idx=np.array([[A.index(c) for c in w] for w in words])
    return lp[np.arange(lp.shape[0])[None,:],idx].sum(axis=1)
def rank(sc,words,w):
    s=sc[words.index(w)]; return int((sc>s).sum())+1
out={'slots':{}}
S=d['line2_word_slots']
for key,n in (('p3',7),('p6',5)):
    words=DICT[n]
    sp=scores(S['primary_'+key]['P'],words); ss=scores(S['secondary_'+key]['P'],words)
    for w in (['VICTIMS','VIEWING','REMAINS','FINDING'] if n==7 else ['WRECK','MAJOR']):
        print(w, rank(sp,words,w), rank(ss,words,w), round(float(sp[words.index(w)]),2))
    out['slots'][key]={'n':n,'words':words,
      'LP':{'primary':LPm(S['primary_'+key]['P']),'secondary':LPm(S['secondary_'+key]['P'])},
      'sc':{'primary':[round(float(x),3) for x in sp],'secondary':[round(float(x),3) for x in ss]}}
    for v,arr in out['slots'][key]['sc'].items():
        a=np.array(arr)
        for w in (['VICTIMS','VIEWING','REMAINS','FINDING'] if n==7 else ['WRECK','MAJOR']): print('  rounded',v,w,int((a>a[words.index(w)]+1e-9).sum())+1)
k=[w for w in d['line3_known_words'] if w['word']=='FORT'][0]
words=DICT[4]; sp=scores(k['P'],words)
for w in ['FORT','BAND','MILK','FURY']: print(w, rank(sp,words,w))
out['slots']['fort']={'n':4,'words':words,'LP':{'primary':LPm(k['P'])},'sc':{'primary':[round(float(x),3) for x in sp]}}
out['line3']=[{kk:(v if kk!='P' else [[round(x,4) for x in r] for r in v]) for kk,v in w.items() if kk!='raw'} for w in d['line3_known_words']]
for kk in ['controls','candidates','exploratory','blind_letter_test','calibration','synthetic_word_test','signal_ratio','grain','line2_word_runs','dictionary_sizes']: out[kk]=d[kk]
json.dump(out,open('site_data.json','w'),separators=(',',':'))
import os; print(os.path.getsize('site_data.json'))
