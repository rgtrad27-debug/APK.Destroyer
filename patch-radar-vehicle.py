from pathlib import Path
import sys

path = Path(sys.argv[1] if len(sys.argv) > 1 else "mauricio-financas-nome-fixo.html")
html = path.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global html
    count = html.count(old)
    if count != 1:
        raise SystemExit(f"Patch interrompido: {label}: esperado 1 trecho, encontrado {count}.")
    html = html.replace(old, new, 1)

replace_once(
"var CATS={Mercado:['🛒','#f2c14e'],Moradia:['🏠','#6fe0a8'],Transporte:['🚌','#7ab8ff'],Automóvel:['🚗','#ff9ff3'],Alimentação:['🍽','#ff8a7a'],Saúde:['💊','#c9a0ff'],Lazer:['🎬','#ffb36b'],Contas:['💡','#5fd6d6'],Educação:['📚','#e6e07a'],Outros:['✨','#b0c4c0']};",
"var CATS={Mercado:['🛒','#f2c14e'],Moradia:['🏠','#6fe0a8'],Transporte:['🚌','#7ab8ff'],Alimentação:['🍽','#ff8a7a'],Saúde:['💊','#c9a0ff'],Lazer:['🎬','#ffb36b'],Contas:['💡','#5fd6d6'],Educação:['📚','#e6e07a'],Outros:['✨','#b0c4c0'],'Carro/Moto':['🚗','#ff9ff3']};",
"categorias e cores"
)
replace_once(
"function cur(){return S.tx.filter(inPeriod).sort(function(a,b){return b.d.localeCompare(a.d)})}",
"function cur(){return S.tx.filter(inPeriod).sort(function(a,b){return b.d.localeCompare(a.d)})}\nfunction expenseCategory(t){return t&&(t.vehicleId||t.c==='Automóvel'||t.c==='Carro/Moto')?'Carro/Moto':(t.c||'Outros')}",
"normalização das despesas do veículo"
)
replace_once(
"tx.forEach(function(t){if(t.t==='r')inc+=t.v;else{out+=t.v;by[t.c]=(by[t.c]||0)+t.v}});",
"tx.forEach(function(t){if(t.t==='r')inc+=t.v;else{out+=t.v;var category=expenseCategory(t);by[category]=(by[category]||0)+t.v}});",
"total de despesas do resumo"
)

start = html.index("function radar(by,tot){")
end = html.index("\nfunction comparison(tx){", start)
if start < 0 or end < 0:
    raise SystemExit("Função radar não localizada.")
radar = r'''function radar(by,tot){
  var groups={
    Mercado:['Mercado','Alimentação'],
    Moradia:['Moradia','Contas'],
    Transporte:['Transporte'],
    Saúde:['Saúde'],
    Lazer:['Lazer'],
    'Carro/Moto':['Carro/Moto','Automóvel'],
    Outros:['Educação','Outros']
  };
  var palette=['#22a7ff','#ff9d00','#00df72','#a64cff','#00d8ee','#ff75c8','#ffd21f'];
  var names=Object.keys(groups);
  var entries=names.map(function(k,i){
    var value=groups[k].reduce(function(sum,name){return sum+(by[name]||0)},0);
    return {name:k,value:value,color:palette[i]};
  }).filter(function(e){return e.value>0});
  if(!entries.length){
    $('radar').innerHTML='<div class="empty">O radar aparecerá aqui conforme você adicionar despesas.</div>';
    $('radartip').textContent='Nenhuma dimensão registrada ainda.';
    return;
  }
  var rawMax=Math.max.apply(null,entries.map(function(e){return e.value}));
  var power=Math.pow(10,Math.floor(Math.log(rawMax)/Math.LN10));
  var fraction=rawMax/power;
  var step=fraction<=1?1:fraction<=2?2:fraction<=5?5:10;
  var scale=step*power;
  var cx=160,cy=128,R=88,n=entries.length;
  function point(i,r){var a=-Math.PI/2+i*2*Math.PI/n;return [cx+Math.cos(a)*r,cy+Math.sin(a)*r]}
  var vals=entries.map(function(e,i){return point(i,Math.max(5,R*e.value/scale))});
  var svg='<svg viewBox="0 0 320 260" role="img" aria-label="Radar dinâmico das despesas registradas">';
  if(n>=3){
    var pts=vals.map(function(p){return p[0]+','+p[1]}).join(' ');
    svg+='<polygon points="'+pts+'" fill="#00df72" fill-opacity=".13" stroke="#00df72" stroke-width="2.8" stroke-linejoin="round"/>';
  }else if(n===2){
    svg+='<line x1="'+vals[0][0]+'" y1="'+vals[0][1]+'" x2="'+vals[1][0]+'" y2="'+vals[1][1]+'" stroke="#00df72" stroke-width="2.8" stroke-linecap="round"/>';
  }
  entries.forEach(function(e,i){
    var p=vals[i],a=-Math.PI/2+i*2*Math.PI/n;
    var lx=cx+Math.cos(a)*(R+22),ly=cy+Math.sin(a)*(R+22);
    svg+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="6" fill="'+e.color+'" stroke="#ffffff" stroke-width="1.8"/>';
    svg+='<text x="'+lx+'" y="'+ly+'" fill="#e6fff5" font-size="10" font-weight="700" text-anchor="middle" dominant-baseline="middle">'+esc(e.name)+'</text>';
  });
  svg+='</svg>';
  var legend='<div class="radar-legend">'+entries.map(function(e){
    return '<button data-rk="'+esc(e.name)+'"><i class="dot" style="background:'+e.color+'"></i>'+esc(e.name)+'<b>'+brl(e.value)+'</b></button>';
  }).join('')+'</div>';
  $('radar').innerHTML='<div class="radarbox">'+svg+'</div>'+legend;
  $('radartip').textContent='Escala dinâmica: '+brl(scale)+'. Toque em uma dimensão para ver o percentual.';
  $('radar').querySelectorAll('[data-rk]').forEach(function(b){b.onclick=function(){
    var key=b.getAttribute('data-rk'),entry=entries.filter(function(e){return e.name===key})[0],value=entry?entry.value:0;
    $('radartip').textContent=key+': '+brl(value)+' ('+(tot?Math.round(value/tot*100):0)+'% das despesas).';
  }});
}'''
html = html[:start] + radar + html[end:]

replace_once(
"tx.forEach(function(t){if(t.t==='r')income+=t.v;else{expense+=t.v;by[t.c]=(by[t.c]||0)+t.v}});",
"tx.forEach(function(t){if(t.t==='r')income+=t.v;else{expense+=t.v;var category=expenseCategory(t);by[category]=(by[category]||0)+t.v}});",
"total de despesas dos relatórios"
)
replace_once(
"var ic=t.t==='r'?'💰':(CATS[t.c]||CATS.Outros)[0],d=t.d.split('-');",
"var cat=t.t==='r'?t.c:expenseCategory(t),ic=t.t==='r'?'💰':(CATS[cat]||CATS.Outros)[0],d=t.d.split('-');",
"ícone dos lançamentos"
)
replace_once("esc(t.n||t.c)","esc(t.n||cat)","descrição dos lançamentos")
replace_once("'+t.c+' · '+d[2]", "'+esc(cat)+' · '+d[2]", "categoria dos lançamentos")
replace_once(
"(CATS[t.c]||CATS.Outros)[0]",
"(CATS[expenseCategory(t)]||CATS.Outros)[0]",
"ícone dos relatórios recentes"
)
replace_once("esc(t.n||t.c)","esc(t.n||expenseCategory(t))","descrição dos relatórios recentes")
replace_once("esc(t.c)+' · '+d[2]", "esc(expenseCategory(t))+' · '+d[2]", "categoria dos relatórios recentes")

replace_once(
"var list=type==='d'?Object.keys(CATS):RC;",
"var list=type==='d'?Object.keys(CATS).filter(function(c){return c!=='Carro/Moto'}):RC;",
"seletor de categorias comuns"
)
replace_once(
"var rec={id:ed?ed.id:Date.now()+''+Math.floor(Math.random()*999),t:type,v:Math.round(v*100)/100,c:cat,n:draw.n||'',d:draw.d||iso};if(ed&&ed.vehicleId){rec.vehicleId=ed.vehicleId;rec.vehicleCat=ed.vehicleCat;rec.km=ed.km;}if(ed)S.tx=S.tx.map(function(t){return t.id===ed.id?rec:t});else S.tx.push(rec);save();",
"var rec={id:ed?ed.id:Date.now()+''+Math.floor(Math.random()*999),t:type,v:Math.round(v*100)/100,c:ed&&ed.vehicleId?'Carro/Moto':cat,n:draw.n||'',d:draw.d||iso};if(ed&&ed.vehicleId){rec.vehicleId=ed.vehicleId;rec.vehicleCat=ed.vehicleCat;rec.km=ed.km;}if(ed)S.tx=S.tx.map(function(t){return t.id===ed.id?rec:t});else S.tx.push(rec);save();",
"preservação da categoria ao editar veículo"
)
replace_once(
"c:'Automóvel',n:$('vd').value.trim()||cat,d:d,vehicleId:true",
"c:'Carro/Moto',n:$('vd').value.trim()||cat,d:d,vehicleId:true",
"lançamento do veículo como despesa"
)

path.write_text(html, encoding="utf-8")
print("Radar dinâmico e integração Carro/Moto aplicados; lançamentos antigos de Automóvel continuam contabilizados.")
