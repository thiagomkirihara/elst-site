# Site da ELST — contexto do projeto

Site institucional da **ELST Consultoria e Treinamentos** (Segurança e Medicina do Trabalho).
Quem cuida do site é o usuário desta sessão; o cliente é a ELST. Responda sempre em **português**,
com instruções simples, passo a passo, sem jargão. O usuário costuma mandar prints de telas
(Search Console, Perfil da Empresa, celular) e pede mensagens prontas para enviar ao cliente.

## Dados da empresa (públicos, já usados no site)
- Nome: ELST Consultoria em Segurança e Medicina do Trabalho / ELST Consultoria e Treinamentos
- CNPJ 54.889.291/0001-40 · WhatsApp (11) 99191-6177 (`5511991916177`)
- Domínio: https://elstconsultoria.com.br · Plataforma de cursos: https://treinamentoonline.net.br/
- Já atendeu empresas que prestaram serviço no Rock in Rio e no Lollapalooza (confirmado pelo cliente; citado só no cartão "Eventos de grande porte" em Setores, não na página Sobre); +8.000 logins na plataforma (atualizado em 12/2026).
- **Cidade/região atendida ainda não informada** — não inventar endereço.

## Hospedagem e fluxo de trabalho
- GitHub Pages, publicado a partir da branch `main` (arquivo `CNAME`). Site estático, sem build.
- Fluxo: alterar numa branch `claude/...` → abrir Pull Request → **o cliente aprova a prévia** → **o usuário faz o merge**. Nunca fazer push na `main`.
- Prévia para o cliente: Netlify ligado ao repositório (deploy preview de cada PR, com link próprio). O `netlify.toml` põe
  `noindex` em tudo no Netlify e bloqueia `/.claude/`. Não fazer merge antes do OK do cliente.
- Depois do merge, o site atualiza em ~2 min; se o navegador mostrar a versão antiga: Ctrl + F5.
- A pasta `.claude/` não é publicada (o GitHub Pages ignora pastas que começam com ponto).

## Estrutura
- `index.html` — página inicial (HTML, CSS e JS num arquivo só). Seções: `#inicio`, `#solucoes`
  (abas geradas pelo array `sols`), `#treinamentos` (etiquetas `#courses`), `#setores` (array `sects`),
  `#orcamento`, `#duvidas` (array `faqs`), `#contato`. A página inicial não tem seção/faixa "Sobre" (pedido do cliente):
  "Sobre" no menu e no rodapé vai direto para a página /sobre/.
- Setores: cartões compactos (ícone + nome), sem etiquetas de NR (pedido do cliente); "Eventos de grande porte" em destaque.
- Topo: sem "para empresas de 50 a mais de 1.000 colaboradores" (pedido do cliente: não limitar porte). Links do WhatsApp usam `data-wa="mensagem"`.
- Páginas internas, todas geradas por `.claude/gerar_paginas.py` com o estilo `assets/servico.css`:
  `/pgr/`, `/pcmso/`, `/ltcat/`, `/ordem-de-servico/`, `/esocial-sst/`, `/treinamentos-nr/`
  (catálogo `#cursos` com os 29 cursos da plataforma, lista `CURSOS` no gerador, enviada pelo cliente em 12/2026: cada cartão
  tem "Ver mais sobre o curso" com resumo e orçamento; no fim, "Não encontrou o treinamento?" com WhatsApp. Âncoras `#nr-05`,
  `#nr-11-empilhadeira`, `#loto` etc.),
  `/treinamentos-nr/nr-35/`, `/treinamentos-nr/nr-10/`, `/sobre/` (feita com o que temos; completar com ano de fundação,
  cidade, história e fotos quando o cliente mandar), `/duvidas-frequentes/` (34 perguntas, juntadas das páginas).
- Para mudar texto de página interna: editar `.claude/gerar_paginas.py` e rodar `python3 .claude/gerar_paginas.py`
  na raiz (reescreve as páginas e o `sitemap.xml`). Não editar o HTML gerado à mão.
- Página nova: incluir no gerador, no rodapé da página inicial (`nav.ft-s`) e, se for NR, no mapa `NR_URL`
  do `index.html`. Depois do merge, avisar o usuário para **reenviar o sitemap** e pedir indexação.

## Links da página inicial para as páginas internas (discretos, de propósito)
- "Saiba mais →" ao lado de "Solicitar orçamento" em cada solução (campo `url` no array `sols`).
- Etiquetas de Treinamentos na inicial: NR 05, 06, 10, 12, 18, 23, 33, 35 e "+ todas as NRs" (NR 11 saiu a pedido do cliente;
  continua na faixa que corre e na página de treinamentos). Elas viram links via `NR_URL`/`nrLink()`; as que têm link mostram seta ↗.
  NR 01 → /ordem-de-servico/, NR 07 → /pcmso/, NR 10 e NR 35 → páginas próprias, demais → `/treinamentos-nr/#nr-XX`.
  A inicial NÃO lista o catálogo, só as etiquetas e o link "Ver todos os treinamentos disponíveis →" (pedido do cliente).
- "Dúvidas" no menu, "Ver todas as dúvidas →" e o cartão "Não encontrou sua dúvida?" com WhatsApp.
- Linha "Serviços:" no rodapé com as páginas (NR 35 e NR 10 saíram do rodapé a pedido do cliente; as páginas continuam).
- Pedido da cliente: onde aparece NR 01, escrever "NR 01 – Ordem de Serviço" (as pessoas não ligam uma coisa à outra);
  onde aparece NR 05, "NR 05 – CIPA" (mapa `NR_LABEL` no `index.html`). PGR aparece como "PGR (antigo PPRA)".
- Decisão: não colocar blocos grandes de links na página inicial — ela existe para converter (WhatsApp).

## Regras de conteúdo
- **Não publicar dados que precisem de confirmação**: cargas horárias, prazos do eSocial, prazos de
  reciclagem, dias para dispensa de exame, e quem da equipe assina (médico/engenheiro). Usar textos gerais
  ("conforme a norma"). Exceção: "acima de 2 metros" na NR 35 (está na norma).
- **Manter riscos psicossociais no PGR** (pedido do usuário).
- O cliente confirmou que trabalha com **todas as NRs** e **atende todos os setores** (12/2026): pode escrever isso.
- Direção defensiva, manipulação de alimentos e metrologia foram incluídos e depois **retirados a pedido do cliente** (foco em SST). Não colocar.
- Solução APR (Análise Preliminar de Risco) incluída nas abas, sem página própria por enquanto.
- Não inventar números (anos de mercado, quantidade de clientes) nem depoimentos.
- Sempre verificar no celular (390px) e no computador (1280–1920px). Já houve corte do título
  "em conformidade" em telas ≥1280px — corrigido limitando o tamanho do `.hero h1` em duas colunas.

## SEO já feito
- Imagem de compartilhamento (WhatsApp/Facebook/LinkedIn): `assets/compartilhar.jpg` (1200×630), usada no `og:image` de todas
  as páginas. O logo com fundo transparente não aparecia no WhatsApp.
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
