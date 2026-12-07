# Site da ELST — contexto do projeto

Site institucional da **ELST Consultoria e Treinamentos** (Segurança e Medicina do Trabalho).
Quem cuida do site é o usuário desta sessão; o cliente é a ELST. Responda sempre em **português**,
com instruções simples, passo a passo, sem jargão. O usuário costuma mandar prints de telas
(Search Console, Perfil da Empresa, celular) e pede mensagens prontas para enviar ao cliente.

## Dados da empresa (públicos, já usados no site)
- Nome: ELST Consultoria em Segurança e Medicina do Trabalho / ELST Consultoria e Treinamentos
- CNPJ 54.889.291/0001-40 · WhatsApp (11) 99191-6177 (`5511991916177`)
- Domínio: https://elstconsultoria.com.br · Plataforma de cursos: https://treinamentoonline.net.br/
- Já atendeu empresas que prestaram serviço no Rock in Rio e no Lollapalooza; +5.000 logins na plataforma.
- **Cidade/região atendida ainda não informada** — não inventar endereço.

## Hospedagem e fluxo de trabalho
- GitHub Pages, publicado a partir da branch `main` (arquivo `CNAME`). Site estático, sem build.
- Fluxo: alterar numa branch `claude/...` → abrir Pull Request → **o usuário faz o merge**. Nunca fazer push na `main`.
- Depois do merge, o site atualiza em ~2 min; se o navegador mostrar a versão antiga: Ctrl + F5.
- A pasta `.claude/` não é publicada (o GitHub Pages ignora pastas que começam com ponto).

## Estrutura
- `index.html` — página inicial (HTML, CSS e JS num arquivo só). Seções: `#inicio`, `#solucoes`
  (abas geradas pelo array `sols`), `#treinamentos` (etiquetas `#courses`), `#setores` (array `sects`),
  `#orcamento`, `#sobre`, `#duvidas` (array `faqs`), `#contato`. Links do WhatsApp usam `data-wa="mensagem"`.
- Páginas internas, todas geradas por `.claude/gerar_paginas.py` com o estilo `assets/servico.css`:
  `/pgr/`, `/pcmso/`, `/ltcat/`, `/ordem-de-servico/`, `/esocial-sst/`, `/treinamentos-nr/`
  (uma seção por NR: `#nr-05`, `#nr-06`, `#nr-10`, `#nr-11`, `#nr-12`, `#nr-18`, `#nr-23`, `#nr-33`, `#nr-35`),
  `/treinamentos-nr/nr-35/`, `/treinamentos-nr/nr-10/`, `/duvidas-frequentes/` (34 perguntas, juntadas das páginas).
- Para mudar texto de página interna: editar `.claude/gerar_paginas.py` e rodar `python3 .claude/gerar_paginas.py`
  na raiz (reescreve as páginas e o `sitemap.xml`). Não editar o HTML gerado à mão.
- Página nova: incluir no gerador, no rodapé da página inicial (`nav.ft-s`) e, se for NR, no mapa `NR_URL`
  do `index.html`. Depois do merge, avisar o usuário para **reenviar o sitemap** e pedir indexação.

## Links da página inicial para as páginas internas (discretos, de propósito)
- "Saiba mais →" ao lado de "Solicitar orçamento" em cada solução (campo `url` no array `sols`).
- Etiquetas de NR em Treinamentos e Setores viram links via `NR_URL`/`nrLink()`; as que têm link mostram seta ↗.
  NR 01 → /pgr/, NR 07 → /pcmso/, NR 10 e NR 35 → páginas próprias, demais → `/treinamentos-nr/#nr-XX`.
  NR 17 e NR 32 não têm página (ficam sem link).
- "Dúvidas" no menu, "Ver todas as dúvidas →" e o cartão "Não encontrou sua dúvida?" com WhatsApp.
- Linha "Serviços:" no rodapé com todas as páginas.
- Decisão: não colocar blocos grandes de links na página inicial — ela existe para converter (WhatsApp).

## Regras de conteúdo
- **Não publicar dados que precisem de confirmação**: cargas horárias, prazos do eSocial, prazos de
  reciclagem, dias para dispensa de exame, e quem da equipe assina (médico/engenheiro). Usar textos gerais
  ("conforme a norma"). Exceção: "acima de 2 metros" na NR 35 (está na norma).
- **Manter riscos psicossociais no PGR** (pedido do usuário).
- Não escrever "todas as NRs"; citar as principais + "entre outras". NR 17 e NR 20 não estão confirmadas como cursos.
- Não inventar números (anos de mercado, quantidade de clientes) nem depoimentos.
- Sempre verificar no celular (390px) e no computador (1280–1920px). Já houve corte do título
  "em conformidade" em telas ≥1280px — corrigido limitando o tamanho do `.hero h1` em duas colunas.

## SEO já feito
- Canonical, Open Graph, dados estruturados (empresa, serviços, FAQ, breadcrumbs), `robots.txt`, `sitemap.xml` (10 URLs).
- Google Search Console: domínio verificado por TXT no Registro.br; sitemap processado com 10 páginas;
  indexação solicitada para as 10 páginas em 06/12/2026 (status inicial "Detectada, mas não indexada" — normal).
- Perfil da Empresa no Google: criado, categoria "Segurança e saúde ocupacional", logo quadrada, capa,
  WhatsApp (`wa.me` com "Vim pelo Google"), descrição de ~700 caracteres. Verificação do perfil: pendente/acompanhar.

## Pendências e próximos passos
- Conferir indexação (`site:elstconsultoria.com.br`, relatório Páginas) e depois Desempenho.
- Perfil no Google: concluir verificação, cadastrar serviços, área de atendimento, pedir avaliações, fotos reais.
- Links externos: Instagram, LinkedIn, Facebook, plataforma de cursos, diretórios (Apontador, Guia Mais etc.).
- Site: informar cidade/região; incluir mineração e siderurgia nos setores; fotos reais; Google Analytics;
  páginas para mais NRs (11, 12, 33) e por setor; novas dúvidas.
- O usuário tem um checklist interativo no claude.ai (artefato "Checklist SEO ELST") onde marca o que já fez.
