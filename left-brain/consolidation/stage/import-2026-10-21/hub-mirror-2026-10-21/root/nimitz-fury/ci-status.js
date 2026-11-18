(function(){
  'use strict';
  var list=document.getElementById('ci-status'),gen=document.getElementById('ci-generated');
  if(!list)return;
  function li(t,s){var e=document.createElement('li');e.textContent=t;if(s){var m=document.createElement('small');m.textContent=s;e.appendChild(m);}return e;}
  fetch('data/ci_status.json',{cache:'no-store'}).then(function(r){if(!r.ok)throw new Error(r.status);return r.json();}).then(function(d){
    list.textContent='';
    var prs=d.open_prs||[];
    if(!prs.length)list.appendChild(li('No open pull requests'));
    prs.forEach(function(p){
      var c=p.checks||{};
      list.appendChild(li('#'+p.number+' '+(c.conclusion||'no checks').toUpperCase(),p.title+(c.completed_at?' · '+c.completed_at:'')));
    });
    if(d.latest_run){list.appendChild(li('main: '+String(d.latest_run.conclusion||d.latest_run.status).toUpperCase(),d.latest_run.name+' · '+d.latest_run.updated_at));}
    if(gen)gen.textContent='Refreshed '+(d.generated_at||'unknown');
  }).catch(function(){list.textContent='';list.appendChild(li('CI status unavailable'));});
})();
