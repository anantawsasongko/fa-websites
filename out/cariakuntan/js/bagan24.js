/* Bagan dan lipatan 24 Des 2026: gerak saat terlihat, buka lipatan dari tautan #anchor */
(function(){var d=document,h=d.documentElement,q=[].slice.call(d.querySelectorAll('.b24'));
if('IntersectionObserver' in window&&q.length){h.classList.add('b24js');
var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');o.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
q.forEach(function(x){o.observe(x)});}else q.forEach(function(x){x.classList.add('on')});
function b(){var i;try{i=decodeURIComponent(location.hash.slice(1))}catch(e){return}var t=i&&d.getElementById(i);if(!t)return;var p=t.parentElement,k=0;while(p){if(p.tagName==='DETAILS'&&!p.open){p.open=true;k=1}p=p.parentElement}if(k)t.scrollIntoView()}
addEventListener('hashchange',b);b();
addEventListener('beforeprint',function(){d.querySelectorAll('details.lp24').forEach(function(x){x.open=true});q.forEach(function(x){x.classList.add('on')})})})();
