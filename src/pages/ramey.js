const D=/*__CORE__*/null,A='ABCDEFGHIJKLMNOPQRSTUVWXYZ',$=s=>document.querySelector(s);
const el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
const fmt=n=>n.toLocaleString('en-US'),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const pct=x=>x<.1?x.toFixed(2)+'%':x<10?x.toFixed(1)+'%':Math.round(x)+'%';
const img=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=s});
const css=getComputedStyle(document.documentElement);

/* the line: letters sit under the ink they are said to be */
(()=>{
 const M=Terrain.meta,L=$('#line'),S=$('#said'),narrow=()=>innerWidth<=820;
 const W=D.line;let T=new Terrain($('#terrain'),{from:M.x0,to:M.x0+M.w}),btn=[],cur=1;
 const lab={c:'known',ok:'fits',no:'does not fit',un:'undecided'};
 W.forEach((w,i)=>{const b=el('button',w.k);b.type='button';b.setAttribute('aria-label',w.w+', '+lab[w.k]);
  w.x.forEach((x,j)=>{const s=el('span',null,w.w[j]);s.dataset.x=x;s.setAttribute('aria-hidden','true');b.appendChild(s)});
  b.appendChild(el('em',null,lab[w.k]));b.onclick=()=>pick(i);b.onpointerenter=e=>{if(e.pointerType==='mouse')pick(i)};L.appendChild(b);btn.push(b)});
 const P=56;
 function place(){const m=narrow(),a=m?W[1].x[0]-P-40:M.x0,z=m?W[4].x[4]+P+40:M.x0+M.w;T.window(a,z);const w=L.clientWidth;
  W.forEach((o,i)=>{const b=btn[i],x0=o.x[0]-P,x1=o.x[o.x.length-1]+P;b.hidden=m&&(i<1||i>4);
   b.style.left=(x0-a)/(z-a)*w+'px';b.style.width=(x1-x0)/(z-a)*w+'px';
   b.querySelectorAll('span').forEach(s=>s.style.left=(s.dataset.x-x0)/(z-a)*w+'px')});rays()}
 function pick(i){cur=i;btn.forEach((b,j)=>b.setAttribute('aria-pressed',i===j));const o=W[i];T.select(o.x[0]-P,o.x[o.x.length-1]+P);
  S.innerHTML='<h3>'+o.h+'</h3><p>'+o.t+'</p>'}
 /* two pairs of sight lines: memo to sheet, line to terrain */
 function rays(){const R=$('#rays'),c=$('#cone').getBoundingClientRect(),q=e=>{const r=e.getBoundingClientRect();return{l:r.left-c.left,r:r.right-c.left,t:r.top-c.top,b:r.bottom-c.top}};
  const m=q($('#memo')),s=q($('.shw')),t=q($('#terrain')),bd=q($('#band')),e=T.edge(0),m2=narrow();
  // on a phone only part of the line is drawn as terrain, so the rays start from that part
  const sx=x=>s.l+(s.r-s.l)*(x*1800/10500)/1800,bl=m2?sx(W[1].x[0]):bd.l,br=m2?sx(W[4].x[4]):bd.r;
  const yb=x=>{const b=D.bandy;const X=(x-s.l)/(s.r-s.l)*1800;let k=0;while(k<b.length-2&&b[k+1][0]<X)k++;const[x0,y0]=b[k],[x1,y1]=b[k+1];return s.t+(y0+(y1-y0)*Math.max(0,Math.min(1,(X-x0)/(x1-x0))))/560*(s.b-s.t)};
  const p=(x,y,X,Y)=>`<path d="M${x.toFixed(1)},${y.toFixed(1)}L${X.toFixed(1)},${Y.toFixed(1)}"/>`;
  const top=t.t+(t.b-t.t)*.36;
  R.innerHTML=p(m.l,m.b,s.l,s.t)+p(m.r,m.b,s.r,s.t)+p(bl,Math.max(yb(bl),s.t),t.l+e[0],top)+p(br,yb(br),t.l+e[1],top);
  // hide the part of each ray that would cross the pictures
  R.setAttribute('width',c.width);R.setAttribute('height',c.height)}
 place();pick(1);new ResizeObserver(place).observe(document.body);addEventListener('load',place);document.fonts.ready.then(place);
})();

/* filters */
const px=(im,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data,g=new Float32Array(w*h);for(let i=0;i<g.length;i++)g[i]=d[i*4];return g};
const put=(cv,g,w,h)=>{cv.width=w;cv.height=h;const x=cv.getContext('2d'),o=x.createImageData(w,h);for(let i=0;i<w*h;i++){const v=Math.max(0,Math.min(255,g[i]));o.data[i*4]=o.data[i*4+1]=o.data[i*4+2]=v;o.data[i*4+3]=255}x.putImageData(o,0,0)};
function blur(g,w,h,r){const t=new Float32Array(g.length),o=new Float32Array(g.length),n=2*r+1,c=(v,m)=>v<0?0:v>m?m:v;
 for(let y=0;y<h;y++){let s=0;for(let x=-r;x<=r;x++)s+=g[y*w+c(x,w-1)];for(let x=0;x<w;x++){t[y*w+x]=s/n;s+=g[y*w+c(x+r+1,w-1)]-g[y*w+c(x-r,w-1)]}}
 for(let x=0;x<w;x++){let s=0;for(let y=-r;y<=r;y++)s+=t[c(y,h-1)*w+x];for(let y=0;y<h;y++){o[y*w+x]=s/n;s+=t[c(y+r+1,h-1)*w+x]-t[c(y-r,h-1)*w+x]}}return o}
const stat=g=>{let m=0;for(const v of g)m+=v;m/=g.length;let s=0;for(const v of g)s+=(v-m)**2;const q=Float32Array.from(g).sort(),f=p=>q[Math.floor((q.length-1)*p)];return{m,sd:Math.sqrt(s/g.length),f}};
img('a/word7.jpg').then(im=>{if(!im)return;const w=889,h=168,g0=px(im,w,h),cv=$('#enh'),S=$('#enhSeg');
 const F=[['As scanned','Nothing applied. One letter spans about 112 of these pixels.',g=>g],
 ['Contrast','Dark made darker, light made lighter. The grain gets the same boost as the ink.',g=>{const{f}=stat(g),a=f(.02),b=f(.98);return g.map(v=>(v-a)/(b-a)*255)}],
 ['Sharpen','Edges appear. Most of them are edges of grain.',g=>{const b=blur(g,w,h,6),{m}=stat(g);return g.map((v,i)=>m+(v-b[i])*3.2+(v-m)*.5)}],
 ['Smooth','The speckle goes, and so does whatever letter detail survived. They live at the same scale.',g=>{const b=blur(blur(g,w,h,6),w,h,6),{m,sd}=stat(b);return b.map(v=>128+(v-m)*46/sd)}],
 ['Black or white','Every pixel is forced to one side. It looks decisive. It is not.',g=>{const b=blur(g,w,h,4),m=stat(b).f(.45);return b.map(v=>v<m?22:236)}]];
 const go=k=>{put(cv,F[k][2](g0),w,h);$('#enhCap').textContent=F[k][1];[...S.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k))};
 F.forEach(([n],i)=>{const b=el('button',null,n);b.type='button';b.onclick=()=>go(i);S.appendChild(b)});go(0)});

/* letters */
img('a/line3.jpg').then(im=>{if(!im)return;const cv=$('#gmCv'),cx=cv.getContext('2d'),seq=[];
 D.line3.forEach(w=>[...w.word].forEach((c,i)=>seq.push({c,x:w.x[i],p:w.P[i],w:w.word,e:i===w.word.length-1})));
 let k=0,you=0,bot=0,n=0;const PIT=114.85,SW=PIT*2.7,SH=SW/2;
 const K=$('#gmKbd');[...A].forEach(c=>{const b=el('button',null,c);b.type='button';b.setAttribute('aria-label','Letter '+c);b.onclick=()=>ans(c);K.appendChild(b)});
 const tally=()=>{$('#gmYou').textContent=you+' of '+n;$('#gmBot').textContent=bot+' of '+n};
 function show(){const s=seq[k],W=cv.width,H=cv.height;cx.fillStyle='#1A1A1A';cx.fillRect(0,0,W,H);cx.imageSmoothingQuality='high';
  cx.drawImage(im,s.x-D.l3x0-SW/2,72-SH/2,SW,SH,0,0,W,H);const c=W/2,d=PIT/SW*W/2;cx.strokeStyle='#F7F1E8';cx.setLineDash([7,6]);cx.lineWidth=2;cx.beginPath();cx.moveTo(c-d,0);cx.lineTo(c-d,H);cx.moveTo(c+d,0);cx.lineTo(c+d,H);cx.stroke();cx.setLineDash([]);
  $('#gmQ').textContent=`Letter ${k+1} of ${seq.length}. Which is it?`;$('#gmWord').innerHTML=seq.map((q,j)=>(j===k?'<b>?</b>':j<k?q.c:'\u00b7')+(q.e?'&ensp;':'')).join('');
  $('#gmAsk').hidden=false;$('#gmRes').hidden=true}
 function ans(c){const s=seq[k],o=s.p.map((p,i)=>[p,A[i]]).sort((a,b)=>b[0]-a[0]),g=o[0][1];n++;if(c===s.c)you++;if(g===s.c)bot++;tally();
  $('#gmAsk').hidden=true;const R=$('#gmRes');R.hidden=false;const last=k===seq.length-1;
  R.innerHTML=`<h3>${c===s.c?'Right. It is':'No. It is'} ${s.c}, from ${s.w}.</h3><p>The software answered ${g}${g===s.c?', and was right':', and was wrong'}. It gave ${o.slice(0,3).map(([p,q])=>q+' '+Math.round(p*100)+'%').join(', ')}.</p>${last?`<p>You read ${you} of 14, the software ${bot}. Chance alone gets about one in 26. That is as far as reading goes.</p>`:''}<button type="button" class="btn">${last?'Start again':'Next letter'}</button>`;
  const b=R.querySelector('button');b.onclick=()=>{if(last){k=you=bot=n=0;tally()}else k++;show()};b.focus({preventScroll:true})}
 show()});

/* the instrument */
(async()=>{
 const[atlas,gr]=await Promise.all([img('a/glyphs.jpg'),img('a/grain.jpg')]);const C=224;
 const SL={fort:{n:4,t:'FORT, the known word',f:'a/fort.jpg',pre:['FORT','BAND','MILK','FURY'],w:'four'},
  word7:{n:7,t:'The seven-letter word',f:'a/word7.jpg',pre:['VICTIMS','VIEWING','REMAINS','PINNING'],w:'seven'},
  word5:{n:5,t:'The five-letter word',f:'a/word5.jpg',pre:['WRECK','MAJOR','CRASH','FIELD'],w:'five'}};
 let key='word5',view='primary',W=null;const store={fort:'FORT',word7:'VICTIMS',word5:'WRECK'};
 const im={};for(const k in SL)im[k]=await img(SL[k].f);
 const lp=v=>D.slots[key].LP[v]||D.slots[key].LP.primary,word=()=>store[key];
 const score=(w,v)=>[...w].reduce((s,c,i)=>s+lp(v)[i][A.indexOf(c)],0);
 function draw(){const I=D.as[key],g=px(im[key],I.w,I.h),st=stat(g);put($('#scan'),g,I.w,I.h);
  const o=document.createElement('canvas');o.width=I.w;o.height=I.h;const x=o.getContext('2d',{willReadFrequently:true});x.fillStyle='#000';x.fillRect(0,0,I.w,I.h);x.globalCompositeOperation='lighten';
  [...word()].forEach((c,i)=>{const j=A.indexOf(c);if(j>=0&&i<I.s.length)x.drawImage(atlas,j*C,0,C,C,I.s[i]-I.x0-C/2,72-C/2,C,C)});
  const d=x.getImageData(0,0,I.w,I.h).data,pa=st.f(.8),am=Math.max(20,pa-st.f(.12))*1.15,out=new Float32Array(I.w*I.h);let gd=null;
  if($('#grain').checked)gd=px(gr,420,120);
  for(let i=0;i<out.length;i++){out[i]=pa-d[i*4]/255*am;if(gd){const X=i%I.w,Y=(i/I.w)|0;out[i]+=(gd[(Y%120)*420+X%420]-128)*am/78}}
  put($('#pred'),out,I.w,I.h);
  const B=$('#cells');B.innerHTML='';I.s.forEach((sx,i)=>{const c=word()[i]||'',p=c?Math.exp(lp(view)[i][A.indexOf(c)]):0,b=el('div',null,`<span>${c||'\u00b7'}</span><i><u style="width:${(p*100).toFixed(1)}%"></u></i><small>${!c?'':p<.0995?(p*100).toFixed(1)+'%':Math.round(p*100)+'%'}</small>`);
   b.style.left=(sx-I.x0)/I.w*100+'%';b.style.width=88/I.w*100+'%';B.appendChild(b)})}
 const rank=(w,v)=>{const d=W[SL[key].n],a=d.sc[v];if(!a)return null;const j=d.w.indexOf(w),s=j>=0?a[j]:score(w,v);let r=1;for(const q of a)if(q>s+1e-9)r++;return{r,n:a.length,s,j,p:r/a.length*100}};
 function verdict(){const w=word(),n=SL[key].n,O=$('#out');if(w.length<n){O.innerHTML=`<p class="q">${n-w.length} more letter${n-w.length>1?'s':''}.</p>`;return}
  if(!W){O.innerHTML='<p class="q">Loading the dictionary.</p>';return}
  const a=rank(w,'primary'),b=rank(w,'secondary');let t,h;
  if(!b){h=a.p<=5?'Fits the ink':a.p<=20?'In between':'Does not fit';t=`<p>${a.r===1?'No other word fits':fmt(a.r-1)+' of '+fmt(a.n)+' four-letter words fit'} better.</p>`+(w==='FURY'?'<p>The true word is FORT, in 4th place. First place is not a reading.</p>':w==='FORT'?'<p>This is the true word. It lands near the top, though not first.</p>':'')}
  else{const s=[a.p,b.p],k=s.every(x=>x<=5)?0:s.every(x=>x>20)?2:1,nm=D.named.includes(w);h=(nm?['Compatible','Undecided','Contradicted']:['Fits the ink','In between','Does not fit'])[k];
   t=`<p>${a.r===1?`Of ${fmt(a.n)} words, none fits better`:`${fmt(a.r-1)} of ${fmt(a.n)} words ${a.r===2?'fits':'fit'} better`}. In the second version, ${b.r===1?'none does either':fmt(b.r-1)+(b.r===2?' does':' do')}.</p><p class="sm q">${['Top 5% both times.','The two versions put it on different sides of the pass marks.','Outside the top 20% both times.'][k]} ${nm?'This word was named before the final run.':D.own.includes(w)?'The software suggested this word from the same pixels, so its rank is not evidence.':'You chose this after seeing the pixels, so it is exploration and not a test.'}</p>`}
  if(a.j<0)t+='<p class="sm q">Not in the dictionary used, so this is where it would land.</p>';O.innerHTML=`<h3>${h}</h3>`+t}
 /* every word a dot */
 const cv=$('#lex'),cx=cv.getContext('2d');let P=null,raf=0,mix=1,from=null,hov=-1,LW,LH,DPR;
 function layout(){const d=W&&W[SL[key].n],r=cv.getBoundingClientRect();if(!d||r.width<50)return;LW=r.width;LH=r.height;DPR=Math.min(2,devicePixelRatio||1);cv.width=LW*DPR;cv.height=LH*DPR;
  const all=Object.values(d.sc),lo=Math.min(...all.map(a=>a.reduce((x,y)=>Math.min(x,y)))),hi=Math.max(...all.map(a=>a.reduce((x,y)=>Math.max(x,y)))),pad=10,base=LH-46;let gp=LW<560?4.6:7,sz;
  P={d,lo,hi,base,pad,X:s=>pad+(s-lo)/(hi-lo)*(LW-2*pad),v:{}};
  const ord=v=>{const a=d.sc[v];return[...a.keys()].sort((i,j)=>a[j]-a[i])},O={};for(const v in d.sc)O[v]=ord(v);
  // the largest dot for which the tallest column still leaves room for the labels, in both versions
  for(;;gp-=.2){let ok=true;const least=gp<1.6;for(const v in d.sc){const a=d.sc[v],o=O[v],c=2,bw=c*gp,cnt={},x=new Float32Array(a.length),y=new Float32Array(a.length);let mx=0;
    for(const i of o){const b=Math.floor((P.X(a[i])-pad)/bw),q=cnt[b]||0;cnt[b]=q+1;x[i]=pad+b*bw+(c-1-q%c)*gp+gp/2;y[i]=base-gp-Math.floor(q/c)*gp;mx=Math.max(mx,Math.floor(q/c))}
    if(!least&&mx*gp>base-(LW<560?96:112)){ok=false;break}const rk=new Int32Array(a.length);o.forEach((i,q)=>rk[i]=q);P.v[v]={x,y,rk,a,o}}if(ok)break}
  P.sz=gp*.7}
 function paint(){if(!P||!P.v.primary)return;const V=P.v[view]||P.v.primary,n=V.a.length,F=from&&mix<1?from:null,e=mix<1?1-Math.pow(1-mix,3):1;
  cx.setTransform(DPR,0,0,DPR,0,0);cx.clearRect(0,0,LW,LH);const s=P.sz,pos=i=>F?[F.x[i]+(V.x[i]-F.x[i])*e,F.y[i]+(V.y[i]-F.y[i])*e]:[V.x[i],V.y[i]];
  for(let z=0;z<3;z++){cx.fillStyle=['rgba(247,241,232,.36)','rgba(247,241,232,.64)','#F7F1E8'][z];for(let i=0;i<n;i++){const f=V.rk[i]/n,q=f<.05?2:f<.2?1:0;if(q!==z)continue;const[x,y]=pos(i);cx.fillRect(x-s/2,y-s/2,s,s)}}
  const sX=f=>P.X(V.a[V.o[Math.floor(n*f)]]);cx.font='13.5px Ronzino,sans-serif';cx.fillStyle='#BDB09C';cx.strokeStyle='#f7f1e866';cx.lineWidth=1;
  cx.beginPath();cx.moveTo(0,P.base+.5);cx.lineTo(LW,P.base+.5);cx.stroke();
  const a20=sX(.2),a5=sX(.05);cx.setLineDash([3,4]);for(const x of[a20,a5]){cx.beginPath();cx.moveTo(x,P.base);cx.lineTo(x,P.base+9);cx.stroke()}cx.setLineDash([]);
  cx.textAlign='left';cx.fillText(LW<560?'Worse fit':'Fits the ink worse',0,P.base+36);cx.textAlign='right';cx.fillText(LW<560?'Better fit':'Fits the ink better',LW,P.base+36);
  if(LW>560){cx.textAlign='center';cx.fillText('top 20%',a20,P.base+22);cx.fillText('top 5%',a5,P.base+22)}
  const tag=(x,y,t,sub,h,big)=>{cx.strokeStyle='#F7F1E8';cx.lineWidth=big?1.5:1;cx.beginPath();cx.moveTo(x,y-5);cx.lineTo(x,h+6);cx.stroke();
   cx.font=(big?'500 '+(LW<560?24:30)+'px':'500 19px')+' "Season Mix",serif';const w1=cx.measureText(t).width;cx.font='13.5px Ronzino,sans-serif';const w2=cx.measureText(sub).width,w=Math.max(w1,w2);
   let l=x+8,al='left';if(l+w>LW){l=x-8;al='right'}cx.textAlign=al;cx.fillStyle='#1A1A1A';cx.fillRect(al==='left'?l-3:l-w-3,h-(big?24:16),w+6,big?46:38);
   cx.fillStyle='#F7F1E8';cx.font=(big?'500 '+(LW<560?24:30)+'px':'500 19px')+' "Season Mix",serif';cx.fillText(t,l,h);cx.fillStyle='#BDB09C';cx.font='13.5px Ronzino,sans-serif';cx.fillText(sub,l,h+18)};
  const w=word();if(w.length===SL[key].n){const j=P.d.w.indexOf(w),R=rank(w,V===P.v.primary?'primary':view);let x,y;if(j>=0)[x,y]=pos(j);else{x=P.X(Math.max(P.lo,R.s));y=P.base-7}
   cx.save();cx.translate(x,y);cx.fillStyle='#F7F1E8';cx.beginPath();cx.arc(0,0,6.5,0,7);cx.fill();cx.strokeStyle='#1A1A1A';cx.lineWidth=2;cx.stroke();cx.restore();tag(x,y,w,ord(R.r)+' of '+fmt(R.n),30,true)}
  if(hov>=0){const[x,y]=pos(hov);cx.fillStyle='#F7F1E8';cx.fillRect(x-4,y-4,8,8);tag(x,y,P.d.w[hov],ord(V.rk[hov]+1),Math.max(74,y-40),false)}}
 const ord=n=>{const t=n%100,u=n%10;return fmt(n)+(t>10&&t<14?'th':u===1?'st':u===2?'nd':u===3?'rd':'th')};
 const anim=()=>{mix=Math.min(1,mix+.045);paint();raf=mix<1?requestAnimationFrame(anim):0};
 const near=e=>{if(!P)return;const r=cv.getBoundingClientRect(),X=e.clientX-r.left,Y=e.clientY-r.top,V=P.v[view]||P.v.primary;let b=-1,m=24*24;for(let i=0;i<V.x.length;i++){const d=(V.x[i]-X)**2+(V.y[i]-Y)**2;if(d<m){m=d;b=i}}if(b!==hov){hov=b;paint()}};
 cv.addEventListener('pointermove',near);cv.addEventListener('pointerdown',near);cv.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){hov=-1;paint()}});
 cv.addEventListener('click',()=>{if(hov>=0){store[key]=P.d.w[hov];all()}});
 function all(){const s=SL[key];$('#word').value=word();$('#word').maxLength=s.n;$('#wn').textContent=s.w;draw();verdict();paint();
  [...$('#presets').children].forEach(b=>b.setAttribute('aria-pressed',b.textContent===word()));
  const n=W?W[s.n].w.length:D.sizes[s.n];$('#lexT').textContent=`All ${fmt(n)} ${s.w}-letter words, by how well they match the ink`;
  cv.setAttribute('aria-label',`All ${fmt(n)} ${s.w}-letter words as dots, from worst to best fit. ${W&&word().length===s.n?word()+' ranks '+ord(rank(word(),view==='secondary'&&key!=='fort'?'secondary':'primary').r)+'.':''}`)}
 function slot(k){key=k;hov=-1;[...$('#slot').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));$('#presets').innerHTML='';SL[k].pre.forEach(p=>{const b=el('button',null,p);b.type='button';b.onclick=()=>{store[key]=p;all()};$('#presets').appendChild(b)});
  $('#views').style.visibility=k==='fort'?'hidden':'';layout();all()}
 for(const k in SL){const b=el('button',null,SL[k].t);b.type='button';b.dataset.k=k;b.onclick=()=>slot(k);$('#slot').appendChild(b)}
 [['primary','Type as drawn'],['secondary','Type adapted to the memo']].forEach(([v,t])=>{const b=el('button',null,t);b.type='button';b.setAttribute('aria-pressed',v===view);
  b.onclick=()=>{if(v===view||!P)return;from=P.v[view]||P.v.primary;view=v;hov=-1;mix=RM?1:0;[...$('#views').children].forEach(x=>x.setAttribute('aria-pressed',x===b));draw();all();if(!raf&&!RM)raf=requestAnimationFrame(anim)};$('#views').appendChild(b)});
 $('#word').addEventListener('input',e=>{store[key]=e.target.value.toUpperCase().replace(/[^A-Z]/g,'').slice(0,SL[key].n);all()});
 $('#grain').onchange=draw;slot('fort');
 let cw=0;new ResizeObserver(()=>{if(Math.abs(cv.clientWidth-cw)>1){cw=cv.clientWidth;layout();paint()}}).observe(cv);
 const get=()=>fetch('words.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(async j=>{W=j;await document.fonts.ready;layout();all()}).catch(()=>{$('#out').innerHTML='<p>The dictionary did not load, so ranks are missing. Reload the page to try again.</p>'});
 const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();get()}},{rootMargin:'1200px'});io.observe($('#test'));
})();
