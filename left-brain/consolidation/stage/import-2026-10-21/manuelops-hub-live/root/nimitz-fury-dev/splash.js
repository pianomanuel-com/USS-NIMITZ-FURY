// USS-NIMITZ-FURY approach splash (dev, 2026-10-13). ~35s, skippable, honors reduced motion.
(function(){
  var DEST="bridge/", DUR=35000, done=false;
  var reduced=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function go(){ if(done) return; done=true; var f=document.getElementById("flash"); if(f) f.className="on";
    setTimeout(function(){ location.replace(DEST); }, reduced?0:1200); }
  window.NIMITZ_SPLASH={duration:DUR,dest:DEST,go:go};
  document.getElementById("skip").addEventListener("click",go);
  document.addEventListener("keydown",function(e){ if(e.key==="Escape"||e.key==="Enter"||e.key===" ") go(); });
  setTimeout(go, reduced?1500:DUR);
})();
