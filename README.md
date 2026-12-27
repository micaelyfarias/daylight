# Daylight

*Sua vida, seus planos, seu universo.*
Uma criação de Maria Micaely Farias de Araújo.

Planner digital completo para meninas e mulheres com rotina puxada: estudos, trabalho, autocuidado, ciclo, finanças, treinos e sonhos, num visual rosa e aesthetic.

## O que tem aqui

| Caminho | O que é |
|---|---|
| `index.html` | O protótipo completo do Daylight, num arquivo só (o mesmo publicado no Claude). |
| `prompt-lovable.md` | O pedido detalhado para construir o app de verdade no Lovable (login, banco de dados, app instalável). |
| `tools/build_site.py` | Gera a pasta `site/`: a versão instalável (PWA) para publicar em qualquer hospedagem, como o Netlify. |
| `tools/make_icons.js` | Gera os ícones do app em `assets/icons/` (precisa de Playwright). |
| `tools/make_test_copy.py` | Gera `parts/test.html`, a cópia usada nos testes no navegador e pelo `make_icons.js`. |
| `assets/icons/` | Ícones do app (globo espelhado com "Daylight"). |

## Funções

Painel, tarefas, agenda, lembretes (remédios e contas com botão para o Google Agenda), autocuidado (água, sono, hora de dormir, skincare, cronograma capilar, produtos acabando), treinos (divisão, cargas, recordes), humor e diário (retrospectiva do mês e pote da gratidão), música (artistas favoritos e playlists), hábitos, ciclo e anticoncepcional, signo, estudos (cronograma, revisão espaçada, foco com alarme, modo semana de provas), finanças (parcelas, assinaturas, orçamento, simulador), compras, cardápio da semana, livros, carreira (cursos gratuitos), metas 2027, planner de férias, Vision Board e wallpapers. Mascotes que reagem a cada ação, incluindo uma "mini eu" personalizável, e temas de cor.

## Publicar a versão instalável

```bash
python3 tools/build_site.py
```

Depois arraste a pasta `site/` para https://app.netlify.com/drop. Para atualizar, arraste de novo em **Deploys**.

Nessa versão os dados de cada pessoa ficam só no aparelho dela (com backup em Ajustes) e os botões de IA não aparecem.
