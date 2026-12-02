/* Contact chooser: every link to Instagram DM opens a popup with Instagram, Messenger, WhatsApp and email. */
(function(){
  if(document.getElementById('contact')||!window.HTMLDialogElement) return;
  var lg=(document.documentElement.lang||'').slice(0,2);
  var T=lg==='da'?{title:'Hvor vil du skrive til mig?',hint:'Husk at sende ordet',close:'Luk',em:'Mail'}:lg==='sv'?{title:'Var vill du skriva till mig?',hint:'Kom ihåg att skicka ordet',close:'Stäng',em:'Mejl'}:{title:'How do you want to reach me?',hint:'Remember to send the word',close:'Close',em:'Email'};
  var L={ig:'https://ig.me/m/martin.emde',fb:'https://m.me/100025572150775',wa:'https://wa.me/4521993183',em:'mailto:martinemde@protonmail.com'};
  var I={ig:'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>',fb:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C7 3 3 6.7 3 11.3c0 2.6 1.3 4.9 3.3 6.4V21l3-1.7c.9.3 1.8.4 2.7.4 5 0 9-3.7 9-8.4S17 3 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M7.5 13.5l3-3.2 2 2 3-3.2-3 3.2-2-2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',wa:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8.2c.3-.4.8-.4 1 0l.7 1.5c.1.3 0 .6-.2.8l-.5.5c.6 1.3 1.6 2.3 2.9 2.9l.5-.5c.2-.2.5-.3.8-.2l1.5.7c.4.2.4.7 0 1-.6.6-1.5.9-2.3.6-2.4-.8-4.2-2.6-5-5-.3-.8 0-1.7.6-2.3z" fill="currentColor"/></svg>',em:'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'};
  var css='.mc-d{border:0;padding:0;background:transparent;max-width:min(92vw,420px);width:100%;font-family:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif}'+
  '.mc-d::backdrop{background:rgba(15,42,34,.6)}'+
  '.mc-b{background:#F8F7F3;color:#2A3D35;border-radius:26px;padding:1.6rem 1.4rem 1.4rem;display:grid;gap:1.1rem;position:relative}'+
  '.mc-b h2{margin:0;font-family:"Archivo","Helvetica Neue",Arial,sans-serif;font-weight:900;font-size:1.6rem;line-height:1.05;letter-spacing:-.01em;text-transform:none;padding-right:2.5rem;color:#0F2A22}'+
  '.mc-h{margin:0;color:#55675E;font-size:.98rem}.mc-h b{font-family:"Archivo",Arial,sans-serif;font-weight:900;color:#2A3D35}'+
  '.mc-g{display:grid;grid-template-columns:1fr 1fr;gap:.7rem}'+
  '.mc-g a{display:grid;justify-items:center;gap:.45rem;padding:1rem .5rem;border:2px solid #0F2A22;border-radius:18px;background:#fff;color:#0F2A22;text-decoration:none;font-family:"Archivo",Arial,sans-serif;font-weight:800;font-size:1rem;transition:transform .15s ease,background .15s ease}'+
  '.mc-g a:hover,.mc-g a:focus-visible{background:#8EE89B;transform:translateY(-2px);outline:none}'+
  '.mc-g svg{width:34px;height:34px}'+
  '.mc-x{position:absolute;top:1rem;right:1rem;width:40px;height:40px;border-radius:50%;border:1.5px solid #55675E;background:transparent;color:#2A3D35;font-size:1.4rem;line-height:1;cursor:pointer}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var d=document.createElement('dialog');d.className='mc-d';d.setAttribute('aria-labelledby','mc-t');
  d.innerHTML='<div class="mc-b"><button class="mc-x" type="button" autofocus aria-label="'+T.close+'">&times;</button><h2 id="mc-t">'+T.title+'</h2><p class="mc-h" hidden>'+T.hint+' <b></b>.</p><div class="mc-g">'+
    '<a data-to="ig" target="_blank" rel="noopener">'+I.ig+'Instagram</a><a data-to="fb" target="_blank" rel="noopener">'+I.fb+'Messenger</a><a data-to="wa" target="_blank" rel="noopener">'+I.wa+'WhatsApp</a><a data-to="em">'+I.em+T.em+'</a></div></div>';
  document.body.appendChild(d);
  var hint=d.querySelector('.mc-h');
  function open(k){
    d.querySelector('[data-to=ig]').href=L.ig;d.querySelector('[data-to=fb]').href=L.fb;
    d.querySelector('[data-to=wa]').href=L.wa+(k?'?text='+k:'');d.querySelector('[data-to=em]').href=L.em+(k?'?subject='+k:'');
    hint.hidden=!k;if(k)hint.querySelector('b').textContent=k;d.showModal();
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="https://ig.me/m/martin.emde"]');
    if(!a||d.contains(a))return;
    e.preventDefault();
    var k=a.getAttribute('data-contact');
    if(k===null){var m=(a.textContent||'').match(/OPTIMIZE|OPPORTUNITY/);k=m?m[0]:'';}
    open(k);
  });
  d.querySelector('.mc-x').addEventListener('click',function(){d.close()});
  d.addEventListener('click',function(e){if(e.target===d)d.close()});
  d.querySelectorAll('.mc-g a').forEach(function(a){a.addEventListener('click',function(){setTimeout(function(){d.close()},100)})});
})();
