"""Cria parts/test.html: cópia do index.html com o script fora do bloco { },
para que os testes no navegador (Playwright) enxerguem S, save(), go() etc."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L=open(os.path.join(ROOT,'index.html')).read().split('\n')
i=L.index('<script>')+1;j=len(L)-1-L[::-1].index('</script>')-1
assert L[i]=='{' and L[j]=='}',(L[i],L[j])
del L[j];del L[i]
os.makedirs(os.path.join(ROOT,'parts'),exist_ok=True)
open(os.path.join(ROOT,'parts','test.html'),'w').write('\n'.join(L))
print('ok: parts/test.html')
