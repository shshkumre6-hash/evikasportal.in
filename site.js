(function(){
function ist(){var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Kolkata',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),h=0,m=0;p.forEach(function(x){if(x.type==='hour')h=+x.value%24;if(x.type==='minute')m=+x.value});return h*60+m}
function status(){var t=ist();
if(t>=570&&t<600)return['pause','⏸ अभी स्टॉक अपडेट का समय (9:30–10:00) – टोकन जनरेशन बाधित रह सकता है'];
if(t>=480&&t<1200)return['open','✅ पोर्टल के घोषित समय के अनुसार अभी बुकिंग का समय है (सुबह 8 – रात 8)'];
return['closed','🌙 अभी बुकिंग का समय बंद है – सुबह 8:00 बजे से खुलेगा']}
var b=document.getElementById('bk-status');
if(b){var f=function(){var s=status();b.className='bk '+s[0];b.textContent=s[1]+' · भारतीय समय'};f();setInterval(f,60000)}
var c=document.querySelector('link[rel=canonical]'),u=c?c.href:location.href,t=document.title.split(' | ')[0];
var a=document.createElement('a');a.className='wa';a.target='_blank';a.rel='noopener noreferrer';
a.href='https://wa.me/?text='+encodeURIComponent(t+'\n'+u);
a.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.300 1.200-1.800 1.200-.5.1-1 .2-3.300-.7-2.800-1.100-4.600-4-4.700-4.200-.1-.2-1.100-1.400-1.100-2.700s.7-1.900.9-2.200c.2-.2.5-.3.700-.3h.5c.2 0 .4 0 .6.500l.8 2c.1.2.1.4 0 .5l-.4.600-.3.300c-.1.100-.3.300-.1.600.2.300.7 1.200 1.600 1.900 1.100.9 2 1.200 2.300 1.300.3.100.4.100.6-.1l.8-1c.2-.2.4-.2.600-.1l1.900.9c.2.100.4.200.4.300.1.200.1.800-.1 1.400z"/></svg> WhatsApp पर शेयर करें';
var s=document.getElementById('share');
if(s){s.appendChild(a)}else{var up=document.querySelector('.upd');if(up){var w=document.createElement('p');w.appendChild(a);up.after(w)}}
document.querySelectorAll('[data-print]').forEach(function(x){x.addEventListener('click',function(){window.print()})});
})();
