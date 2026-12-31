/* Conteggio visite anonimo delle pagine-guida: stesse regole dell'app (GoatCounter, senza cookie,
   solo sul sito pubblicato, rispetta la scelta "non contare" fatta nelle Impostazioni di VBScout). */
(function(){
  function count(path,isEvent){
    try{
      if(localStorage.getItem('vbscout.noStats')==='1')return;
    }catch(e){}
    if(navigator.onLine===false||!/\.github\.io$/.test(location.hostname))return;
    var q=new URLSearchParams({p:path,rnd:Math.random().toString(36).slice(2)});
    if(isEvent)q.set('e','true');
    else{q.set('t',document.title);if(document.referrer)q.set('r',document.referrer);q.set('s',[screen.width,screen.height,window.devicePixelRatio||1].join(','));}
    // keepalive: la richiesta parte anche se il tocco cambia subito pagina
    fetch('https://vbscout.goatcounter.com/count?'+q,{mode:'no-cors',keepalive:true}).catch(function(){});
  }
  var name=location.pathname.split('/').pop().replace('.html','')||'indice';
  count('/guide/'+name);
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('[data-ev]');
    if(a)count(a.dataset.ev+'-'+name,true);
  });
})();
