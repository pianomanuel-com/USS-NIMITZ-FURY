(function(){
  var API="/api/crossai", t=document.getElementById("t");
  function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
  function load(){ fetch(API+"?type="+encodeURIComponent(document.getElementById("filter").value),{credentials:"same-origin"})
    .then(function(r){return r.json();}).then(function(d){
      document.getElementById("meta").textContent=d.ok?("DB created "+d.created_et+" · "+d.entries.length+" shown"):(d.error||"error");
      t.innerHTML="<tr><th>id</th><th>ET</th><th>from→to</th><th>type v</th><th>parent</th><th>body</th></tr>"+(d.entries||[]).map(function(e){
        return "<tr style='border-top:1px solid #d4af37'><td>"+e.id+"</td><td>"+esc(e.ts_et)+"</td><td>"+esc(e.from_ai)+"→"+esc(e.to_ai)+"</td><td>"+esc(e.type)+" v"+e.version+"</td><td>"+esc(e.parent_id)+"</td><td><pre style='white-space:pre-wrap;margin:0'>"+esc(e.body)+"</pre></td></tr>";}).join("");});}
  document.getElementById("filter").addEventListener("change",load);
  document.getElementById("f").addEventListener("submit",function(ev){ev.preventDefault();
    var o={}; new FormData(ev.target).forEach(function(v,k){o[k]=v;});
    fetch(API,{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)})
      .then(function(r){return r.json();}).then(function(d){document.getElementById("msg").textContent=d.ok?("Logged #"+d.id):d.error; if(d.ok){ev.target.body.value="";load();}});});
  load();
})();
