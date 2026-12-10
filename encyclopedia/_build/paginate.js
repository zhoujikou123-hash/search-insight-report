(function(){
const D=JSON.parse(document.getElementById('data').textContent);
const out=document.getElementById('out');
const W=1424,LIM=674,Z=1.15,RW=330,GAP=34;
const K=D.key;
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function frame(crumb,title,cls){
  const sc=document.createElement('div');sc.className='bk-sc';sc.dataset.title=title.replace(/[，：,].*$/,'');
  const [a,b]=split(title);
  sc.innerHTML=`<div class="bk-pg ${cls||''}"><div class="bk-bc">${esc(D.cat)} / ${esc(crumb)}</div><div class="bk-tag">小红书成人职业兴趣百科 · ${esc(D.cat)}</div>`+
   (title?`<h2 class="bk-t">${esc(a)}<span class="b">${esc(b)}</span></h2><div class="bk-rule"></div>`:'')+`<div class="bk-body"></div></div>`;
  out.appendChild(sc);
  const t=sc.querySelector('.bk-t');if(t){let f=46;while(t.scrollWidth>t.clientWidth&&f>30){f-=2;t.style.fontSize=f+'px'}}
  return sc;
}
function split(t){for(const s of ['，','：',',']){const i=t.indexOf(s);if(i>0&&i<t.length-1)return[t.slice(0,i+1),t.slice(i+1)]}return[t,'']}
function flowIn(sc,w){const b=sc.querySelector('.bk-body');const f=document.createElement('div');f.className='bk-flow r-'+K;f.style.width=(w/Z)+'px';b.appendChild(f);return f}
function finalize(sc,f,w,lim){
  lim=lim||LIM;let h=f.offsetHeight*Z;
  if(h<0.6*lim){let up=Math.min(1.4,Math.sqrt(0.85*lim/h));for(;up>1.02;up-=0.05){f.style.width=(w/(Z*up))+'px';if(f.offsetHeight*Z*up<=lim*0.95)break}
    if(up>1.02){f.style.transform='scale('+(Z*up).toFixed(4)+')';return}f.style.width=(w/Z)+'px';h=f.offsetHeight*Z}
  const s=Math.min(1,lim/h);
  f.style.transform='scale('+(Z*s).toFixed(4)+')';
  if(s<1)f.style.left=((w-w*s)/2)+'px';
}
for(const it of D.items){
  if(it.t==='part'){
    const sc=document.createElement('div');sc.className='bk-sc';sc.dataset.title=it.pn+' '+it.h;
    sc.innerHTML=`<div class="bk-pg bk-div"><div class="bk-orb"></div><div class="bk-orb2"></div><div class="bk-bc">${esc(D.cat)} / ${esc(it.pn)}</div><div class="bk-pn">${esc(it.pn)}</div><div class="bk-dt bk-serif">${esc(it.h)}</div><div class="bk-ds">${esc(it.ps)}<br><span style="font-size:20px;color:#8397be">${esc(it.ps2)}</span></div></div>`;
    out.appendChild(sc);continue;
  }
  if(it.t==='fit'){
    const sc=frame(it.crumb,'',' bk-fitpg');sc.dataset.title=it.title.replace(/[，：].*$/,'');
    const b=sc.querySelector('.bk-body');b.style.top='84px';b.style.bottom='40px';
    const f=document.createElement('div');f.className='bk-flow r-'+K;f.style.width='1240px';f.innerHTML=it.html;b.appendChild(f);
    const h=f.offsetHeight;const s=Math.min(W/1240,(900-124)/h);f.style.transform='scale('+s.toFixed(4)+')';f.style.left=((W-1240*s)/2)+'px';
    continue;
  }
  // sec
  let sc=frame(it.crumb,it.title);let w=W,f;
  if(it.concl){
    w=W-RW-GAP;f=flowIn(sc,w);
    const r=document.createElement('div');r.className='bk-rail r-'+K;r.style.width=(RW/Z)+'px';r.innerHTML=it.concl;sc.querySelector('.bk-body').appendChild(r);
    const rs=Math.min(Z,LIM/r.offsetHeight);r.style.transform='scale('+rs+')';r.style.left=(W-RW)+'px';r.style.right='auto';
  } else f=flowIn(sc,w);
  let n=0;
  for(const u of it.units){
    const tmp=document.createElement('div');tmp.innerHTML=u;const nodes=[...tmp.childNodes];
    const h0=f.offsetHeight;nodes.forEach(x=>f.appendChild(x));const uh=(f.offsetHeight-h0)*Z;
    if(n>0&&f.offsetHeight*Z>(uh<0.3*LIM?LIM/0.7:LIM*1.2)){
      nodes.forEach(x=>x.remove());finalize(sc,f,w);
      sc=frame(it.crumb+' · 续',it.title);w=W;f=flowIn(sc,w);nodes.forEach(x=>f.appendChild(x));n=1;
    } else n++;
  }
  finalize(sc,f,w);
}
document.body.dataset.done='1';
})();
