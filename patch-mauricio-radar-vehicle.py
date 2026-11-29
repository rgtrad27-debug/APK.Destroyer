from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "mauricio-financas-nome-fixo.html")
s=p.read_text(encoding="utf-8")
def once(old,new,label):
    global s
    n=s.count(old)
    if n!=1: raise SystemExit(f"{label}: esperado 1 trecho, encontrado {n}; build cancelado.")
    s=s.replace(old,new,1)
once("var CATS={Mercado:['🛒','#f2c14e'],Moradia:['🏠','#6fe0a8'],Transporte:['🚌','#7ab8ff'],Automóvel:['🚗','#ff9ff3'],Alimentação:['🍽','#ff8a7a'],Saúde:['💊','#c9a0ff'],Lazer:['🎬','#ffb36b'],Contas:['💡','#5fd6d6'],Educação:['📚','#e6e07a'],Outros:['✨','#b0c4c0']};",
"var CATS={Mercado:['🛒','#f2c14e'],Moradia:['🏠','#6fe0a8'],Transporte:['🚌','#7ab8ff'],Alimentação:['🍽','#ff8a7a'],Saúde:['💊','#c9a0ff'],Lazer:['🎬','#ffb36b'],Contas:['💡','#5fd6d6'],Educação:['📚','#e6e07a'],Outros:['✨','#b0c4c0'],'Carro/Moto':['🚗','#ff9ff3']};","categorias")
once("function cur(){return S.tx.filter(inPeriod).sort(function(a,b){return b.d.localeCompare(a.d)})}",
"function cur(){return S.tx.filter(inPeriod).sort(function(a,b){return b.d.localeCompare(a.d)})}\nfunction expenseCategory(t){return t&&(t.vehicleId||t.c==='Automóvel'||t.c==='Carro/Moto')?'Carro/Moto':(t.c||'Outros')}","normalizador")
once("tx.forEach(function(t){if(t.t==='r')inc+=t.v;else{out+=t.v;by[t.c]=(by[t.c]||0)+t.v}});",
"tx.forEach(function(t){if(t.t==='r')inc+=t.v;else{out+=t.v;var category=expenseCategory(t);by[category]=(by[category]||0)+t.v}});","total do resumo")
radar=Path(__file__).with_name("radar-function.js").read_text(encoding="utf-8").strip()
a=s.index("function radar(by,tot){")
b=s.index("\nfunction comparison(tx){",a)
s=s[:a]+radar+s[b:]
once("var ic=t.t==='r'?'💰':(CATS[t.c]||CATS.Outros)[0],d=t.d.split('-');",
"var cat=t.t==='r'?t.c:expenseCategory(t),ic=t.t==='r'?'💰':(CATS[cat]||CATS.Outros)[0],d=t.d.split('-');","lista")
if s.count("esc(t.n||t.c)")!=2: raise SystemExit("descrições de lista/relatórios não conferem")
s=s.replace("esc(t.n||t.c)","esc(t.n||cat)",1)
once("'+t.c+' · '+d[2]", "'+esc(cat)+' · '+d[2]", "categoria da lista")
once("tx.forEach(function(t){if(t.t==='r')income+=t.v;else{expense+=t.v;by[t.c]=(by[t.c]||0)+t.v}});",
"tx.forEach(function(t){if(t.t==='r')income+=t.v;else{expense+=t.v;var category=expenseCategory(t);by[category]=(by[category]||0)+t.v}});","total dos relatórios")
once("recent.map(function(t){var d=t.d.split('-');return '<div class=\"li\"><div class=\"ic\">'+(t.t==='r'?'💰':((CATS[t.c]||CATS.Outros)[0]))+'</div><div class=\"m\"><b>'+esc(t.n||t.c)+'</b><small>'+esc(t.c)+' · '+d[2]+'/'+d[1]+'/'+d[0]+'</small></div><b class=\"'+(t.t==='r'?'ok':'bad')+'\">'+(t.t==='r'?'+':'−')+brl(t.v)+'</b></div>'}).join('')",
"recent.map(function(t){var d=t.d.split('-'),cat=t.t==='r'?t.c:expenseCategory(t);return '<div class=\"li\"><div class=\"ic\">'+(t.t==='r'?'💰':((CATS[cat]||CATS.Outros)[0]))+'</div><div class=\"m\"><b>'+esc(t.n||cat)+'</b><small>'+esc(cat)+' · '+d[2]+'/'+d[1]+'/'+d[0]+'</small></div><b class=\"'+(t.t==='r'?'ok':'bad')+'\">'+(t.t==='r'?'+':'−')+brl(t.v)+'</b></div>'}).join('')","relatórios recentes")
once("c:'Automóvel',n:$('vd').value.trim()||cat", "c:'Carro/Moto',n:$('vd').value.trim()||cat", "despesa de veículo")
once("var type=ed?ed.t:'d',cat=ed?ed.c:'Mercado',today=new Date();",
"var type=ed?ed.t:'d',cat=ed?expenseCategory(ed):'Mercado',today=new Date();","edição")
once("var rec={id:ed?ed.id:Date.now()+''+Math.floor(Math.random()*999),t:type,v:Math.round(v*100)/100,c:cat,n:draw.n||'',d:draw.d||iso};if(ed&&ed.vehicleId){rec.vehicleId=ed.vehicleId;rec.vehicleCat=ed.vehicleCat;rec.km=ed.km;}",
"var rec={id:ed?ed.id:Date.now()+''+Math.floor(Math.random()*999),t:type,v:Math.round(v*100)/100,c:ed&&ed.vehicleId?'Carro/Moto':cat,n:draw.n||'',d:draw.d||iso};if(ed&&ed.vehicleId){rec.vehicleId=ed.vehicleId;rec.vehicleCat=ed.vehicleCat;rec.km=ed.km;}","edição veículo")
once("font-size:30px;font-weight:800;margin-bottom:22px","font-size:28px;font-weight:800;margin-bottom:22px","M na tela")
once(".top b{font-size:25px;letter-spacing:-.6px}",".top b{font-size:23px;letter-spacing:-.6px}","nome no cabeçalho")
if "function expenseCategory(t)" not in s or "Radar dinâmico das despesas registradas" not in s: raise SystemExit("radar/normalizador ausente")
if "c:'Automóvel'" in s: raise SystemExit("novos lançamentos ainda gravam Automóvel")
if 'id="userName"' in s or "S.name" in s: raise SystemExit("cadastro de nome não permitido neste aplicativo")
p.write_text(s,encoding="utf-8")
print("Patch Maurício Finanças aplicado.")
