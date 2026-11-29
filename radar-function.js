function radar(by,tot){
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
  var step=power/10;
  var scale=Math.ceil(rawMax/step)*step;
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
}