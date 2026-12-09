/* التصميم: تبديل اللغة + أحدث مقال + فلترة المقالات */
var FEAT=[
  {cat:{ar:'السياسة الدولية',en:'International politics'},d:{ar:'4 ديسمبر 2026',en:'4 Dec 2026'},
   t:{ar:'الأمن السيبراني في العالم العربي: فجوة القدرات ورهان السيادة الرقمية',en:'Cybersecurity in the Arab World: The Capability Gap and the Digital Sovereignty Bet'},
   s:{ar:'لم يبقَ الفضاء الرقمي مجالًا تقنيًا فحسب، بل أصبح ساحة نفوذ. قراءة في حجم الفجوة بين الدول العربية والقوى الكبرى، وما يعنيه ذلك لسيادتها.',en:'The digital space is no longer merely technical; it has become an arena of influence. A reading of the gap between Arab states and major powers, and what it means for their sovereignty.'}},
  {cat:{ar:'القانون الدولي',en:'International law'},d:{ar:'27 نوفمبر 2026',en:'27 Nov 2026'},
   t:{ar:'الدول غير الساحلية وحق الوصول إلى البحر: قراءة في اتفاقية 1982',en:'Landlocked States and the Right of Access to the Sea: Reading the 1982 Convention'},
   s:{ar:'نحو أربعين دولة بلا سواحل، وحقٌّ نصّت عليه الاتفاقية ولم يكتمل تنفيذه. ما الذي يمنحه القانون، وما الذي تعطّله الجغرافيا والاتفاقات الثنائية؟',en:'Some forty states without a coastline, and a right the Convention set out but never fully delivered. What the law grants, and what geography and bilateral deals hold back.'}},
  {cat:{ar:'الشأن العربي',en:'Arab affairs'},d:{ar:'15 نوفمبر 2026',en:'15 Nov 2026'},
   t:{ar:'محاكاة الدبلوماسية كأداة لتعليم السياسة الخارجية',en:'Diplomatic Simulation as a Tool for Teaching Foreign Policy'},
   s:{ar:'ماذا يتعلم الطالب حين يمثّل دولة ليست دولته؟ عن نماذج المحاكاة، والفرق بين معرفة السياسة وممارستها.',en:'What does a student learn when representing a state that is not their own? On simulation models, and the difference between knowing politics and practising it.'}}
];
var T={latest:{ar:'أحدث مقال',en:'Latest article'},read:{ar:'اقرأ المقال',en:'Read article'}};
var si=0;
function $(s){return document.querySelector(s)}
function bi(o){return '<span data-l="ar">'+o.ar+'</span><span data-l="en">'+o.en+'</span>'}

function rF(){
  var box=$('#feat'); if(!box)return;
  var a=FEAT[si];
  box.innerHTML='<div class="feat-main">'
    +'<div class="meta"><span class="cat">'+bi(T.latest)+'</span><span>'+bi(a.cat)+'</span><span>'+bi(a.d)+'</span></div>'
    +'<h3>'+bi(a.t)+'</h3><p>'+bi(a.s)+'</p></div>'
    +'<div class="feat-side">'
    +'<a class="btn solid sm" href="article.html">'+bi(T.read)+'</a>'
    +'<div class="dots">'+FEAT.map(function(_,i){return '<button type="button" aria-label="'+(i+1)+'" aria-current="'+(i===si)+'" data-s="'+i+'"></button>'}).join('')+'</div>'
    +'</div>';
  box.querySelectorAll('[data-s]').forEach(function(b){b.onclick=function(){si=+b.dataset.s;rF()}});
}

function initLang(){
  var b=$('#langBtn'); if(!b)return;
  b.onclick=function(){
    var to=document.documentElement.lang==='ar'?'en':'ar';
    document.documentElement.lang=to;
    document.documentElement.dir=(to==='ar')?'rtl':'ltr';
    b.textContent=(to==='ar')?'English':'العربية';
  };
}

rF(); initLang();

/* comments: send by email to the site owner */
(function(){
  var slot=document.querySelector('.cmt-slot'); if(!slot) return;
  var to='mohamedaldesouky99@gmail.com';
  var ar=document.documentElement.lang!=='en';
  slot.innerHTML='<section class="cmt">'
    +'<h2>'+(ar?'شارك بتعليق':'Leave a comment')+'</h2>'
    +'<p class="cmt-note">'+(ar?'اكتب تعليقك هنا، وهيتبعت على بريد الموقع للمراجعة قبل النشر.':'Write your comment here. It is sent to the site email for review before publishing.')+'</p>'
    +'<textarea rows="5" placeholder="'+(ar?'اكتب تعليقك…':'Write your comment…')+'"></textarea>'
    +'<div class="cmt-actions"><button type="button" class="btn solid">'+(ar?'أرسل التعليق':'Send comment')+'</button><span class="cmt-msg"></span></div>'
    +'</section>';
  var ta=slot.querySelector('textarea'), btn=slot.querySelector('button'), msg=slot.querySelector('.cmt-msg');
  btn.onclick=function(){
    var v=(ta.value||'').trim();
    if(v.length<2){ msg.textContent=ar?'اكتب تعليقك الأول.':'Write your comment first.'; return; }
    var subj='تعليق على: '+document.title.replace(' — أرشيف تحليلي','');
    window.location.href='mailto:'+to+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(v);
    msg.textContent=ar?'هنفتح تطبيق البريد عشان تبعت التعليق.':'Opening your mail app to send the comment.';
  };
})();

/* share buttons: whatsapp / facebook / copy link */
(function(){
  var rows=document.querySelectorAll('.share-row'); if(!rows.length) return;
  var ar=document.documentElement.lang!=='en';
  var wa='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.46 0 9.9-4.45 9.9-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.3-1.96 1.35-.54.05-1.05.24-3.53-.73-2.98-1.18-4.85-4.25-5-4.45-.15-.2-1.2-1.6-1.2-3.05 0-1.45.76-2.16 1.03-2.46.27-.3.59-.37.79-.37.2 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2.02.9 2.17.07.15.12.32.02.52-.1.2-.15.32-.3.5-.15.17-.31.39-.44.52-.15.15-.3.31-.13.61.17.3.76 1.25 1.63 2.03 1.12 1 2.06 1.31 2.36 1.46.3.15.47.13.65-.08.17-.2.73-.85.93-1.15.2-.3.39-.24.66-.14.27.1 1.71.81 2.01.96.3.15.5.22.57.35.07.13.07.75-.17 1.43Z"/></svg>';
  var fb='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.87.24-1.46 1.49-1.46H16.6V4.44A20.6 20.6 0 0 0 14.28 4.3c-2.32 0-3.9 1.42-3.9 4.02v2.18H7.9v3h2.48V21h3.12Z"/></svg>';
  var cp='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.07 0l2.12-2.12a5 5 0 0 0-7.07-7.07L10.7 5.23"/><path d="M14 11a5 5 0 0 0-7.07 0L4.81 13.1a5 5 0 0 0 7.07 7.07l1.41-1.41"/></svg>';
  var mail='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4.5 7.5 12 13l7.5-5.5"/></svg>';
  Array.prototype.forEach.call(rows,function(row){
    var url=window.location.href.split('#')[0];
    var title=row.getAttribute('data-title')||document.title;
    row.innerHTML='<span class="share-lbl">'+(ar?'شارك':'Share')+'</span>'
      +'<a class="sh" target="_blank" rel="noopener" aria-label="WhatsApp" href="https://wa.me/?text='+encodeURIComponent(title+' — '+url)+'">'+wa+'</a>'
      +'<a class="sh" target="_blank" rel="noopener" aria-label="Facebook" href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url)+'">'+fb+'</a>'
      +'<button class="sh" type="button" aria-label="'+(ar?'انسخ الرابط':'Copy link')+'">'+cp+'</button>'
      +'<a class="sh txt" href="mailto:'+(row.getAttribute('data-mail')||'')+'?subject='+encodeURIComponent(title)+'" aria-label="'+(ar?'تواصل معايا':'Contact me')+'">'+mail+'<span>'+(ar?'تواصل معايا':'Contact me')+'</span></a>';
    var b=row.querySelector('button');
    b.onclick=function(){
      var done=function(){ b.classList.add('ok'); b.setAttribute('title',ar?'اتنسخ':'Copied'); setTimeout(function(){ b.classList.remove('ok'); },1600); };
      function fallback(){ var t=document.createElement('textarea'); t.value=url; document.body.appendChild(t); t.select(); try{document.execCommand('copy'); done();}catch(e){} document.body.removeChild(t); }
      if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(url).then(done,fallback); } else { fallback(); }
    };
  });
})();

/* small share icons on cards */
(function(){
  var rows=document.querySelectorAll('.share-mini'); if(!rows.length) return;
  var ar=document.documentElement.lang!=='en';
  var wa='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.46 0 9.9-4.45 9.9-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.3-1.96 1.35-.54.05-1.05.24-3.53-.73-2.98-1.18-4.85-4.25-5-4.45-.15-.2-1.2-1.6-1.2-3.05 0-1.45.76-2.16 1.03-2.46.27-.3.59-.37.79-.37.2 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2.02.9 2.17.07.15.12.32.02.52-.1.2-.15.32-.3.5-.15.17-.31.39-.44.52-.15.15-.3.31-.13.61.17.3.76 1.25 1.63 2.03 1.12 1 2.06 1.31 2.36 1.46.3.15.47.13.65-.08.17-.2.73-.85.93-1.15.2-.3.39-.24.66-.14.27.1 1.71.81 2.01.96.3.15.5.22.57.35.07.13.07.75-.17 1.43Z"/></svg>';
  var fb='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.87.24-1.46 1.49-1.46H16.6V4.44A20.6 20.6 0 0 0 14.28 4.3c-2.32 0-3.9 1.42-3.9 4.02v2.18H7.9v3h2.48V21h3.12Z"/></svg>';
  var cp='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.07 0l2.12-2.12a5 5 0 0 0-7.07-7.07L10.7 5.23"/><path d="M14 11a5 5 0 0 0-7.07 0L4.81 13.1a5 5 0 0 0 7.07 7.07l1.41-1.41"/></svg>';
  Array.prototype.forEach.call(rows,function(row){
    var href=row.getAttribute('data-href')||'';
    var url; try{ url=new URL(href, window.location.href).href.split('#')[0]; }catch(e){ url=window.location.href.split('#')[0]; }
    var title=row.getAttribute('data-title')||document.title;
    row.innerHTML='<a class="sh" target="_blank" rel="noopener" aria-label="WhatsApp" href="https://wa.me/?text='+encodeURIComponent(title+' — '+url)+'">'+wa+'</a>'
      +'<a class="sh" target="_blank" rel="noopener" aria-label="Facebook" href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url)+'">'+fb+'</a>'
      +'<button class="sh" type="button" aria-label="'+(ar?'انسخ الرابط':'Copy link')+'">'+cp+'</button>';
    var b=row.querySelector('button');
    b.onclick=function(ev){
      ev.preventDefault(); ev.stopPropagation();
      var done=function(){ b.classList.add('ok'); setTimeout(function(){ b.classList.remove('ok'); },1600); };
      function fallback(){ var t=document.createElement('textarea'); t.value=url; document.body.appendChild(t); t.select(); try{document.execCommand('copy'); done();}catch(e){} document.body.removeChild(t); }
      if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(url).then(done,fallback); } else { fallback(); }
    };
  });
})();

/* header search: articles + research */
(function(){
  var host=document.getElementById('searchBox'); if(!host) return;
  var src=document.getElementById('searchIndex'); if(!src) return;
  var DATA=[]; try{ DATA=JSON.parse(src.textContent||'[]'); }catch(e){ return; }
  var ar=document.documentElement.lang!=='en';
  function norm(s){
    return (s||'').toString()
      .replace(/[\u064B-\u0652\u0670\u0640]/g,'')
      .replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627')
      .replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647')
      .replace(/\u0624/g,'\u0648').replace(/\u0626/g,'\u064A')
      .replace(/[^\w\u0600-\u06FF\s]/g,' ')
      .toLowerCase().replace(/\s+/g,' ').trim();
  }
  var ICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
  host.innerHTML='<button class="sbtn" type="button" aria-label="'+(ar?'ابحث في الموقع':'Search the site')+'" aria-expanded="false">'+ICON+'</button>'
    +'<div class="spanel" role="dialog" aria-label="'+(ar?'بحث':'Search')+'">'
    +'<div class="sfield">'+ICON+'<input type="search" autocomplete="off" placeholder="'+(ar?'ابحث في المقالات والأبحاث…':'Search articles and papers…')+'" /></div>'
    +'<div class="slist" role="listbox"></div>'
    +'<div class="sempty">'+(ar?'مفيش نتائج مطابقة. جرّب كلمة تانية.':'No matches. Try another word.')+'</div>'
    +'</div>';
  var btn=host.querySelector('.sbtn'), panel=host.querySelector('.spanel'),
      input=host.querySelector('input'), list=host.querySelector('.slist'), empty=host.querySelector('.sempty');
  function nmap(s){
    var out='', map=[];
    for(var i=0;i<s.length;i++){
      var c=s.charAt(i);
      if(/[\u064B-\u0652\u0670\u0640]/.test(c)) continue;
      c=c.replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627').replace(/\u0649/g,'\u064A')
         .replace(/\u0629/g,'\u0647').replace(/\u0624/g,'\u0648').replace(/\u0626/g,'\u064A');
      if(!/[\w\u0600-\u06FF\s]/.test(c)) c=' ';
      c=c.toLowerCase();
      if(c===' '&&(out===''||out.charAt(out.length-1)===' ')) continue;
      out+=c; map.push(i);
    }
    return {n:out.replace(/\s+$/,''),map:map};
  }
  var REFRE=/(توثيق\s+)?(المصادر\s+والمراجع|المراجع\s+والمصادر|قائمة\s+المراجع)/;
  function snippet(it,toks){
    var x0=it.x||'', rm=x0.match(REFRE), x=rm? x0.slice(0,rm.index) : x0,
        m=nmap(x), n=m.n, best=-1, bestBad=9;
    for(var k=0;k<toks.length;k++){
      var from=0, pos;
      for(var g=0;g<15;g++){
        pos=n.indexOf(toks[k],from); if(pos<0) break;
        var a=m.map[Math.max(0,pos-55)]||0, b=m.map[Math.min(m.map.length-1,pos+90)]||x.length;
        var w=x.slice(a,b);
        var bad=(w.match(/[0-9\u0660-\u0669()[\]\u060C.,;:/\-]/g)||[]).length/(w.length||1);
        if(bad<bestBad){bestBad=bad;best=pos;}
        from=pos+toks[k].length;
      }
    }
    if(best<0||bestBad>0.15){ var sm=(it.s||'').trim(); return sm.length>150? sm.slice(0,150)+'\u2026' : sm; }
    var start=m.map[Math.max(0,best-55)]||0, end=m.map[Math.min(m.map.length-1,best+90)]||x.length;
    if(start>0){var sp=x.indexOf(' ',start); if(sp>-1&&sp<start+16) start=sp+1;}
    if(end<x.length){var sp2=x.lastIndexOf(' ',end); if(sp2>start+40) end=sp2;}
    return (start>0?'\u2026':'')+x.slice(start,end).trim()+'\u2026';
  }
  function run(){
    var q=input.value.trim();
    var toks=norm(q).split(' ').filter(function(t){return t.length>1;});
    list.innerHTML=''; empty.classList.remove('on');
    if(!toks.length) return;
    var hits=[];
    DATA.forEach(function(it){
      var T=norm(it.t), S=norm(it.s), C=norm(it.c), X=norm(it.x), score=0;
      for(var i=0;i<toks.length;i++){
        var k=toks[i], hit=false;
        if(T.indexOf(k)>=0){score+=6;hit=true;}
        if(C.indexOf(k)>=0){score+=3;hit=true;}
        if(S.indexOf(k)>=0){score+=3;hit=true;}
        if(X.indexOf(k)>=0){score+=1;hit=true;}
        if(!hit) return;
      }
      hits.push({it:it,score:score});
    });
    hits.sort(function(a,b){return b.score-a.score;});
    hits.slice(0,8).forEach(function(h){
      var it=h.it;
      var a=document.createElement('a');
      a.className='sitem'; a.href=it.u;
      a.innerHTML='<span class="scat">'+it.k+' · '+it.c+' · '+it.d+'</span><b>'+it.t+'</b><span class="ssnip">'+snippet(it,toks)+'</span>';
      list.appendChild(a);
    });
    if(!hits.length) empty.classList.add('on');
  }
  function open(){ panel.classList.add('open'); btn.classList.add('on'); btn.setAttribute('aria-expanded','true'); setTimeout(function(){ input.focus(); },30); }
  function close(){ panel.classList.remove('open'); btn.classList.remove('on'); btn.setAttribute('aria-expanded','false'); }
  btn.onclick=function(e){ e.stopPropagation(); panel.classList.contains('open')?close():open(); };
  input.oninput=run;
  input.onkeydown=function(e){
    if(e.key==='Escape'){ close(); btn.focus(); }
    if(e.key==='Enter'){ var first=list.querySelector('.sitem'); if(first) first.click(); }
  };
  document.addEventListener('click',function(e){ if(!host.contains(e.target)) close(); });
})();

/* reading progress bar */
(function(){
  var bar=document.querySelector('#rprog i'); if(!bar) return;
  var queued=false;
  function y(){ return window.pageYOffset||document.documentElement.scrollTop||0; }
  function upd(){
    queued=false;
    var h=document.documentElement.scrollHeight-window.innerHeight;
    var p=h>0?Math.min(1,Math.max(0,y()/h)):0;
    bar.style.width=(p*100).toFixed(2)+'%';
  }
  function req(){ if(!queued){ queued=true; (window.requestAnimationFrame||function(f){setTimeout(f,16);})(upd); } }
  window.addEventListener('scroll',req,{passive:true});
  window.addEventListener('resize',req);
  upd();
})();

/* soft reveal for cards (JS only; anything that fails leaves content visible) */
(function(){
  try{
    if(!('IntersectionObserver' in window)) return;
    if(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var els=[].slice.call(document.querySelectorAll('.c,.feat,.send-card,.paper-cover,.cv-item,.toc'));
    if(!els.length) return;
    var io=new IntersectionObserver(function(es){
      for(var i=0;i<es.length;i++){
        if(es[i].isIntersecting){ es[i].target.classList.add('rv-in'); io.unobserve(es[i].target); }
      }
    },{rootMargin:'0px 0px -8% 0px',threshold:0.06});
    var vh=window.innerHeight||800;
    els.forEach(function(el){
      var r=el.getBoundingClientRect();
      if(r.top<vh*0.96) return;            /* already on screen: leave it alone */
      el.classList.add('rv');
      io.observe(el);
    });
    /* safety net: anything still hidden while on screen after a moment gets shown */
    setTimeout(function(){
      [].forEach.call(document.querySelectorAll('.rv'),function(el){
        var r=el.getBoundingClientRect();
        if(r.top<vh&&r.bottom>0) el.classList.add('rv-in');
      });
    },1500);
    window.addEventListener('pageshow',function(){
      [].forEach.call(document.querySelectorAll('.rv:not(.rv-in)'),function(el){
        var r=el.getBoundingClientRect();
        if(r.top<vh&&r.bottom>0) el.classList.add('rv-in');
      });
    });
  }catch(e){
    [].forEach.call(document.querySelectorAll('.rv'),function(el){ el.classList.remove('rv'); });
  }
})();
