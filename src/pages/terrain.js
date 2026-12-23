/* Line 2 of the sheet as a landscape. Height is measured darkness, smoothed; nothing is invented between samples. */
(function(){
const T=/*__TERRAIN__*/null;
const raw=atob(T.b64),V=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)V[i]=raw.charCodeAt(i);
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
window.Terrain=function(cv,o){
 o=Object.assign({from:T.x0,to:T.x0+T.w,amp:.34,top:.36,lines:40,lean:.05,grow:true},o||{});
 const cx=cv.getContext('2d');let W,H,D,grow=(RM||!o.grow)?1:0,sel=null,mix=0,raf=0;
 const css=getComputedStyle(cv),ink=o.ink||'26,26,26',bg=o.bg||'#F7F1E8';
 function size(){const r=cv.getBoundingClientRect();if(!r.width)return false;D=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;cv.width=W*D;cv.height=H*D;return true}
 const val=(r,x)=>{const f=(x-T.x0)/T.w*(T.cols-1),i=Math.max(0,Math.min(T.cols-2,Math.floor(f))),t=f-i,k=r*T.cols;return (V[k+i]*(1-t)+V[k+i+1]*t)/255};
 // front row spans the full width, so letters set below line up with the ink above them
 const px=(x,f)=>{const u=(x-o.from)/(o.to-o.from),m=o.lean*(1-f);return (m+u*(1-2*m))*W};
 function rows(a,b,al,lw){const n=o.lines,step=Math.max(2,W/((b-a)/(o.to-o.from)*W)*2);const pts=Math.round((b-a)/(o.to-o.from)*W/2.2);
  for(let k=0;k<n;k++){const f=k/(n-1),r=Math.round(f*(T.rows-1)),y=H*(o.top+f*(.985-o.top)),A=H*o.amp*grow*Math.min(1,Math.min(k+1,n-k)/4)*(.72+.28*f);
   cx.beginPath();for(let i=0;i<=pts;i++){const x=a+(b-a)*i/pts,Y=y-val(r,x)*A;i?cx.lineTo(px(x,f),Y):cx.moveTo(px(x,f),Y)}
   cx.save();const p=new Path2D();for(let i=0;i<=pts;i++){const x=a+(b-a)*i/pts,Y=y-val(r,x)*A;i?p.lineTo(px(x,f),Y):p.moveTo(px(x,f),Y)}
   p.lineTo(px(b,f),y+H*.05);p.lineTo(px(a,f),y+H*.05);p.closePath();cx.fillStyle=bg;cx.fill(p);cx.restore();
   cx.strokeStyle='rgba('+ink+','+(al*(.55+.45*f)).toFixed(3)+')';cx.lineWidth=lw;cx.stroke()}}
 function draw(){if(!W&&!size())return;cx.setTransform(D,0,0,D,0,0);cx.clearRect(0,0,W,H);
  rows(o.from,o.to,sel?1-.62*mix:1,1);
  if(sel&&mix>0){const[a,b]=sel;cx.save();cx.beginPath();cx.moveTo(px(a,0),0);cx.lineTo(px(b,0),0);cx.lineTo(px(b,0),H*o.top);cx.lineTo(px(b,1),H);cx.lineTo(px(a,1),H);cx.lineTo(px(a,0),H*o.top);cx.closePath();cx.clip();
   rows(a,b,mix,1.45);cx.restore()}}
 function tick(){let go=false;if(grow<1){grow=Math.min(1,grow+.035);go=true}if(sel&&mix<1){mix=Math.min(1,mix+.14);go=true}draw();raf=go?requestAnimationFrame(tick):0}
 const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
 this.select=(a,b)=>{sel=a==null?null:[a,b];mix=RM?1:0;kick()};
 this.window=(a,b)=>{o.from=a;o.to=b;size();draw()};
 this.redraw=()=>{size();draw()};
 this.edge=f=>[px(o.from,f),px(o.to,f),H*(o.top+f*(.985-o.top))];
 new ResizeObserver(()=>{size();draw()}).observe(cv);
 const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();kick()}},{threshold:.15});io.observe(cv);
 size();draw();
};
window.Terrain.meta=T;
})();
