import re,json,os,shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE=os.path.join(ROOT,'site')
os.makedirs(os.path.join(SITE,'icons'),exist_ok=True)
for f in os.listdir(os.path.join(ROOT,'assets','icons')):shutil.copy(os.path.join(ROOT,'assets','icons',f),os.path.join(SITE,'icons',f))
s=open(os.path.join(ROOT,'index.html')).read()
def rep(a,b):
    global s;assert s.count(a)==1,a[:60];s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
rep('<title>Daylight</title>','''<title>Daylight · Sua vida, seus planos, seu universo</title>
<meta name="description" content="Daylight: planner completo para organizar estudos, rotina, ciclo, finanças, treinos e sonhos.">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#d9849b">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Daylight">
<meta name="apple-mobile-web-app-status-bar-style" content="default">''')
rep("Nesta versão, o que você registra fica salvo no seu próprio aparelho. Se você usa o Daylight entrando com a sua conta Claude, os dados também ficam numa área privada da sua conta, para aparecerem em outros aparelhos. Essa área é só sua: nem a criadora do Daylight consegue abrir.",
    "Nesta versão, tudo o que você registra fica salvo só no seu próprio aparelho, dentro do navegador ou do app instalado. Nada é enviado para servidores do Daylight, e nem a criadora consegue ver. Por isso, se você limpar os dados do navegador ou trocar de celular, os registros não vão junto: faça backup em Ajustes de vez em quando.")
rep("A criadora não tem acesso às suas tarefas, diário, finanças, ciclo, treinos, fotos nem a qualquer outro registro seu. No máximo, a plataforma mostra a ela informações gerais de uso, como a quantidade de vezes que o app foi aberto.",
    "A criadora não tem acesso às suas tarefas, diário, finanças, ciclo, treinos, fotos nem a qualquer outro registro seu.")
rep("Quando você toca em \"Organiza meu dia\" ou \"Ler mais com as estrelas\", as informações necessárias (por exemplo, suas tarefas do dia ou seu signo) são enviadas ao Claude, da Anthropic, só para criar a resposta. Se preferir, é só não usar esses botões.",
    "Esta versão não usa inteligência artificial. Os botões de IA vão chegar na versão com conta.")
rep('</body>','''<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>
</body>''')
open(os.path.join(SITE,'index.html'),'w').write(s)
m={"name":"Daylight","short_name":"Daylight","description":"Sua vida, seus planos, seu universo.","lang":"pt-BR","start_url":"./","scope":"./","display":"standalone","background_color":"#fbe6ec","theme_color":"#d9849b","orientation":"any",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
open(os.path.join(SITE,'manifest.webmanifest'),'w').write(json.dumps(m,ensure_ascii=False,indent=1))
open(os.path.join(SITE,'sw.js'),'w').write('''const C='daylight-v7';
const CORE=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET')return;
  if(r.mode=='navigate'){e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put('index.html',cp));return res}).catch(()=>caches.match('index.html')));return}
  e.respondWith(caches.match(r).then(hit=>{const net=fetch(r).then(res=>{if(res.ok||res.type=='opaque'){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>hit);return hit||net}))});
''')
