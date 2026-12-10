function fit(){var w=Math.min(1,(window.innerWidth-24)/1600);document.querySelectorAll('.sc').forEach(function(s){s.style.height=(900*w)+'px';s.firstElementChild.style.transform='scale('+w+')';});}
if(!window.matchMedia('print').matches){window.addEventListener('resize',fit);fit();}
