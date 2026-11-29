from pathlib import Path
import sys

path = Path(sys.argv[1] if len(sys.argv) > 1 else "mauricio-financas-nome-fixo.html")
html = path.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global html
    count = html.count(old)
    if count != 1:
        raise SystemExit(f"Patch interrompido: esperado 1 trecho para {label}, encontrado {count}.")
    html = html.replace(old, new, 1)

replace_once(
    '<div class="logo">M</div>',
    '<div class="logo"><img src="icon-financas-3d.svg" alt="Ícone Finanças" style="width:100%;height:100%;object-fit:cover;border-radius:inherit"></div>',
    "logo 3D"
)
replace_once(
    '  <h1 id="lt">Olá, Maurício</h1>',
    '  <h1 id="lt">Bem-vindo!</h1>',
    "título do login"
)
replace_once(
    '  <p class="sub" id="ls">Entre para ver suas finanças.</p>',
    '  <p class="sub" id="ls">Cadastre seu nome e crie uma senha para proteger seus dados.</p>',
    "subtítulo do login"
)
replace_once(
    '  <div class="field"><input id="pw" type="password"',
    '  <div class="field hide" id="namew"><input id="userName" type="text" placeholder="Nome de quem vai utilizar" autocomplete="name" maxlength="40"></div>\n  <div class="field"><input id="pw" type="password"',
    "campo de nome"
)
replace_once(
    '<div class="top"><div><small id="hello">Olá,</small><b>Maurício</b></div>',
    '<div class="top"><div><small id="hello">Olá,</small><b id="displayName">Usuário</b></div>',
    "nome no cabeçalho"
)
replace_once(
    'S=S||{tx:[],hash:null,cred:null}',
    "S=S||{tx:[],hash:null,cred:null,name:''};if(typeof S.name!=='string')S.name=''",
    "migração do perfil"
)
replace_once(
    """function showLogin(){
  $('app').classList.add('hide');$('fab').classList.add('hide');$('bar').classList.add('hide');$('sheet').classList.add('hide');
  $('login').classList.remove('hide');$('pw').value='';$('pw2').value='';$('err').textContent='';
  var first=!S.hash;
  $('pw2w').classList.toggle('hide',!first);
  $('lt').textContent=first?'Bem-vindo, Maurício':'Olá, Maurício';
  $('ls').textContent=first?'Crie uma senha para proteger seus dados.':'Entre para ver suas finanças.';
  $('go').textContent=first?'Criar senha':'Entrar';
  $('bio').classList.toggle('hide',first);
  $('bio').textContent=S.cred?'Entrar com biometria':'Ativar biometria';
}""",
    """function showLogin(){
  $('app').classList.add('hide');$('fab').classList.add('hide');$('bar').classList.add('hide');$('sheet').classList.add('hide');
  $('login').classList.remove('hide');$('pw').value='';$('pw2').value='';$('err').textContent='';
  var first=!S.hash,needsName=!S.name;
  $('namew').classList.toggle('hide',!needsName);$('userName').value=S.name||'';
  $('pw2w').classList.toggle('hide',!first);
  $('lt').textContent=first?'Bem-vindo!':needsName?'Cadastre seu nome':'Olá, '+S.name;
  $('ls').textContent=first?'Informe seu nome e crie uma senha para proteger seus dados.':needsName?'Digite seu nome e sua senha atual para concluir o cadastro.':'Entre para ver suas finanças.';
  $('go').textContent=first?'Criar acesso':needsName?'Salvar nome':'Entrar';
  $('bio').classList.toggle('hide',first||needsName);
  $('bio').textContent=S.cred?'Entrar com biometria':'Ativar biometria';
}""",
    "fluxo de login"
)
replace_once(
    "function enter(){$('login').classList.add('hide');$('app').classList.remove('hide');$('fab').classList.remove('hide');$('bar').classList.remove('hide');render()}",
    "function enter(){$('displayName').textContent=S.name||'Usuário';$('login').classList.add('hide');$('app').classList.remove('hide');$('fab').classList.remove('hide');$('bar').classList.remove('hide');render()}",
    "exibição do nome cadastrado"
)
replace_once(
    """$('go').onclick=async function(){
  var p=$('pw').value;
  if(!S.hash){
    if(p.length<4){$('err').textContent='Use pelo menos 4 caracteres.';return}
    if(p!==$('pw2').value){$('err').textContent='As senhas não conferem.';return}
    S.hash=await sha(p);save();enter();return;
  }
  if(await sha(p)===S.hash)enter();else $('err').textContent='Senha incorreta.';
};""",
    """$('go').onclick=async function(){
  var p=$('pw').value,n=$('userName').value.trim(),first=!S.hash,needsName=!S.name;
  if(needsName&&n.length<2){$('err').textContent='Informe o nome de quem vai utilizar (mínimo de 2 caracteres).';$('userName').focus();return}
  if(first){
    if(p.length<4){$('err').textContent='Use pelo menos 4 caracteres na senha.';return}
    if(p!==$('pw2').value){$('err').textContent='As senhas não conferem.';return}
    S.name=n;S.hash=await sha(p);save();enter();return;
  }
  if(await sha(p)!==S.hash){$('err').textContent='Senha incorreta.';return}
  if(needsName)S.name=n;
  save();enter();
};""",
    "cadastro de nome e senha"
)
replace_once(
    "$('pw').onkeydown=function(e){if(e.key==='Enter')$('go').click()};",
    "$('userName').onkeydown=function(e){if(e.key==='Enter')$('pw').focus()};$('pw').onkeydown=function(e){if(e.key==='Enter')$('go').click()};",
    "atalho de teclado do nome"
)
replace_once(
    "else if(S.cred&&!$('login').classList.contains('hide'))bioAuth(true);",
    "else if(S.cred&&S.name&&!$('login').classList.contains('hide'))bioAuth(true);",
    "autenticação biométrica após cadastro do nome"
)

path.write_text(html, encoding="utf-8")
print("Cadastro de nome pessoal aplicado; chave de armazenamento e dados existentes preservados.")
