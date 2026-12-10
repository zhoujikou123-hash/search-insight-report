(function(){
var scs=[].slice.call(document.querySelectorAll('.bk-sc')),jp=document.getElementById('bk-jump'),cnt=document.getElementById('bk-cnt'),btns=[].slice.call(document.querySelectorAll('[data-go]'));
function fit(){var w=Math.min(1,(window.innerWidth-24)/1600);scs.forEach(function(s){s.style.height=(900*w)+'px';s.firstElementChild.style.transform='scale('+w+')';});}
if(!window.matchMedia('print').matches){window.addEventListener('resize',fit);fit();}
function cur(){var y=window.innerHeight*0.4,c=0;for(var i=0;i<scs.length;i++){if(scs[i].getBoundingClientRect().top<y)c=i;else break;}return c;}
function go(i){i=Math.max(0,Math.min(scs.length-1,i));window.scrollTo({top:scs[i].offsetTop-60,behavior:'auto'});}
function upd(){var c=cur();cnt.textContent=(c+1)+' / '+scs.length;jp.value=scs[c].id;var ch=scs[c].dataset.ch;btns.forEach(function(b){b.classList.toggle('on',b.dataset.go===('c-'+ch)||(ch==='ov'&&b.dataset.go==='cover'));});}
window.addEventListener('scroll',function(){window.requestAnimationFrame(upd);});
jp.onchange=function(){go(scs.indexOf(document.getElementById(jp.value)));};
document.getElementById('bk-prev').onclick=function(){go(cur()-1)};document.getElementById('bk-next').onclick=function(){go(cur()+1)};
btns.forEach(function(b){b.onclick=function(){go(scs.indexOf(document.getElementById(b.dataset.go)));};});
document.addEventListener('keydown',function(ev){if(ev.target.tagName==='SELECT')return;if(ev.key==='ArrowRight'||ev.key==='PageDown'){ev.preventDefault();go(cur()+1)}if(ev.key==='ArrowLeft'||ev.key==='PageUp'){ev.preventDefault();go(cur()-1)}});
document.addEventListener('click',function(ev){var a=ev.target.closest('a[href^="#"]');if(a){var t=document.getElementById(a.getAttribute('href').slice(1));if(t){ev.preventDefault();go(scs.indexOf(t));}}});
upd();
})();
