# Gera as páginas de serviço da ELST a partir de um modelo único.
# Uso, na raiz do repositório:  python3 .claude/gerar_paginas.py
# Reescreve as páginas internas (pgr/, pcmso/, ...) e o sitemap.xml. Não mexe no index.html.
import json, os, html, urllib.parse, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://elstconsultoria.com.br"
WA = "5511991916177"
DATE = datetime.date.today().isoformat()

def wa(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg, safe="")

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor"><use href="#i-wa"/></svg>'
WA_SYMBOL = '<svg width="0" height="0" style="position:absolute"><symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/></symbol></svg>'
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2300a8ef'/%3E%3Cpath d='M32 9 55 32 32 55 9 32z' fill='%23ffd21a' stroke='%23e3262b' stroke-width='4'/%3E%3Ctext x='32' y='38' font-family='Arial' font-weight='900' font-size='15' text-anchor='middle' fill='%231f2466'%3EST%3C/text%3E%3C/svg%3E"

# Todas as páginas, para o rodapé e "outros serviços"
SERVICOS = [("/pgr/", "PGR"), ("/pcmso/", "PCMSO"), ("/ltcat/", "LTCAT"), ("/ordem-de-servico/", "Ordem de Serviço"), ("/esocial-sst/", "eSocial SST")]
TREINOS = [("/treinamentos-nr/", "Treinamentos de NR"), ("/treinamentos-nr/nr-35/", "NR 35"), ("/treinamentos-nr/nr-10/", "NR 10")]
ALL_LINKS = SERVICOS + TREINOS[:1] + [("/sobre/", "Sobre a ELST"), ("/duvidas-frequentes/", "Dúvidas frequentes")]

def esc(s): return html.escape(s, quote=True)

def ck(items, cols=False):
    style = ' style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px 40px"' if cols else ""
    return f'<ul class="ck"{style}>' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def sec_intro(eyebrow, h2, paras, box_title, box_items, id_=None):
    idattr = f' id="{id_}"' if id_ else ""
    ps = "".join(f'<p{" style=\"margin-top:14px\"" if i else ""}>{p}</p>' for i, p in enumerate(paras))
    return f'''<section class="sec"{idattr}>
  <div class="wrap grid2">
    <div><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2>{ps}</div>
    <div class="box"><h3>{box_title}</h3>{ck(box_items)}</div>
  </div>
</section>'''

def sec_list(eyebrow, h2, items, alt=True, intro=None):
    p = f'<p style="max-width:70ch;margin-bottom:18px">{intro}</p>' if intro else ""
    return f'''<section class="sec{' alt' if alt else ''}">
  <div class="wrap"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2>{p}{ck(items, cols=True)}</div>
</section>'''

def sec_steps(h2, steps):
    cards = "".join(f'<div class="card"><div class="n">{i+1:02d}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(steps))
    return f'''<section class="sec">
  <div class="wrap"><span class="eyebrow">Como funciona</span><h2>{h2}</h2><div class="cards">{cards}</div></div>
</section>'''

MSG_DUVIDA = "Olá, ELST! Tenho uma dúvida sobre segurança e medicina do trabalho."
def ask_box():
    return f'<div class="ask"><div><h3>Não encontrou sua dúvida?</h3><p>Fale com um de nossos especialistas pelo WhatsApp e tire sua dúvida sem compromisso.</p></div><a class="btn btn-wa" href="{wa(MSG_DUVIDA)}" target="_blank" rel="noopener">{WA_SVG}Falar com um especialista</a></div>'

def sec_faq(h2, faqs):
    d = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faqs))
    return f'''<section class="sec alt faq">
  <div class="wrap"><span class="eyebrow">Dúvidas</span><h2>{h2}</h2>{d}
  <p style="margin-top:22px"><a class="txt-l" href="/duvidas-frequentes/">Ver todas as dúvidas sobre segurança do trabalho →</a></p>{ask_box()}</div>
</section>'''

def sec_related(current):
    links = "".join(f'<a href="{u}">{n}</a>' for u, n in SERVICOS + TREINOS[:1] if u != current)
    return f'''<section class="sec">
  <div class="wrap"><span class="eyebrow">Outros serviços</span><h2>Complete a documentação de SST</h2><div class="more">{links}</div></div>
</section>'''

def sec_final(h2, msg):
    return f'''<section class="final">
  <div class="wrap"><h2>{h2}</h2><p>Fale com um especialista e receba uma proposta personalizada, sem compromisso.</p>
  <a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener">{WA_SVG}Falar no WhatsApp</a></div>
</section>'''

def plain(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def page(p):
    url = SITE + p["path"]
    crumbs = [("Início", "/")] + p["crumbs"]
    crumb_html = " / ".join(f'<a href="{u}">{n}</a>' for n, u in crumbs[:-1]) + " / " + crumbs[-1][0]
    graph = []
    if p.get("service"):
        graph.append({"@type": "Service", "name": p["h1"], "serviceType": p["service"], "url": url,
                      "description": p["desc"], "areaServed": {"@type": "Country", "name": "Brasil"},
                      "provider": {"@id": SITE + "/#empresa"}})
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
    if p.get("faqs"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p["faqs"]]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    tag = f'<span class="tag">{p["tag"]}</span> ' if p.get("tag") else ""
    second = f'<a class="btn btn-o" href="#{p["anchor"]}">{p["anchor_label"]} ↓</a>' if p.get("anchor") else ""
    foot_links = "".join(f'<a href="{u}">{n}</a>' for u, n in ALL_LINKS)
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#00a8ef">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="ELST Consultoria">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/compartilhar.jpg">
<meta property="og:image:secure_url" content="{SITE}/assets/compartilhar.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ELST – Segurança e Medicina do Trabalho em dia">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/servico.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

<header class="top">
  <div class="wrap">
    <a href="/" aria-label="ELST — início"><img class="logo" src="/assets/logo.png" alt="ELST Consultoria e Treinamentos" width="167" height="54"></a>
    <nav>
      <a href="/#solucoes">Soluções</a>
      <a href="/treinamentos-nr/">Treinamentos</a>
      <a href="/duvidas-frequentes/">Dúvidas</a>
      <a href="/sobre/">Sobre</a>
    </nav>
  </div>
</header>

<main>
<section class="hero">
  <div class="wrap">
    <nav class="crumb" aria-label="Você está em">{crumb_html}</nav>
    <h1>{p["h1"]}</h1>
    <p class="sub">{tag}{p["sub"]}</p>
    <div class="ctas">
      <a class="btn btn-wa" href="{wa(p["wa"])}" target="_blank" rel="noopener">{WA_SVG}{p["cta"]}</a>
      {second}
    </div>
  </div>
</section>

{chr(10).join(p["sections"])}
</main>

<footer>
  <div class="wrap">
    <div class="ft">
      <img src="/assets/logo-light.png" alt="ELST Consultoria e Treinamentos" style="height:54px;width:auto">
      <nav>{foot_links}</nav>
    </div>
    <span>© 2026 ELST Consultoria em Segurança e Medicina do Trabalho · CNPJ 54.889.291/0001-40 · WhatsApp (11) 99191-6177</span>
  </div>
</footer>

<a class="wa-fab" href="{wa(p["wa"])}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{WA_SVG}</a>
{WA_SYMBOL}
</body>
</html>
'''
    out = os.path.join(ROOT, p["path"].strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)
    return p["path"]

def service_page(path, crumb, title, desc, h1, tag, sub, msg, cta, intro, entregas, steps, faqs, final_h2, service):
    return dict(path=path, crumbs=[("Soluções", "/#solucoes"), (crumb, path)], title=title, desc=desc, h1=h1, tag=tag,
                sub=sub, wa=msg, cta=cta, anchor="o-que-e", anchor_label=f"Entenda o {crumb}" if crumb != "eSocial SST" else "Entenda o eSocial SST",
                faqs=faqs, service=service,
                sections=[sec_intro(*intro, id_="o-que-e"), sec_list("O que entregamos", entregas[0], entregas[1]),
                          sec_steps(steps[0], steps[1]), sec_faq(f"Perguntas frequentes sobre {crumb}", faqs),
                          sec_related(path), sec_final(final_h2, msg)])

PASSOS_PADRAO = lambda doc: [("Orçamento", "Você informa o número de funcionários e as atividades. Enviamos a proposta sem compromisso."),
                             ("Levantamento", "Nossa equipe técnica conhece a empresa, os ambientes e as funções."),
                             ("Elaboração", f"Elaboramos o {doc} sob medida, de acordo com a norma."),
                             ("Entrega e suporte", "Entregamos o documento assinado e acompanhamos as revisões e o eSocial.")]

pages = []

# ---------- PGR ----------
FAQ_PGR = [
    ("Quem é obrigado a ter PGR?", "Em regra, toda empresa com empregados regidos pela CLT. MEI, ME e EPP de grau de risco 1 e 2 sem exposição a agentes físicos, químicos ou biológicos podem ser dispensadas de elaborar o PGR, mas precisam declarar essa situação."),
    ("Qual a validade do PGR?", "A NR-01 define prazos para a revisão periódica da avaliação de riscos, e ela também deve ser revista sempre que houver mudanças nos processos, nos ambientes ou após acidentes e doenças do trabalho. Acompanhamos esses prazos para a sua empresa."),
    ("O PGR precisa avaliar riscos psicossociais?", "Sim. Com a atualização da NR-01, o gerenciamento de riscos passou a incluir os fatores de riscos psicossociais relacionados ao trabalho, como sobrecarga, pressão excessiva por metas e assédio. Avaliamos esses fatores no PGR da sua empresa e incluímos as medidas no plano de ação."),
    ("O PGR substituiu o PPRA?", "Sim. Desde 2022 o PPRA deixou de existir e foi substituído pelo PGR, que é mais amplo: abrange todos os riscos ocupacionais, e não apenas os ambientais."),
    ("Quanto tempo leva para ficar pronto?", "Depende do porte da empresa e do número de funções. Após o primeiro contato, informamos o prazo exato na proposta."),
]
pages.append(service_page("/pgr/", "PGR", "PGR (antigo PPRA) – Programa de Gerenciamento de Riscos (NR-01) | ELST",
    "Elaboração de PGR (antigo PPRA) conforme a NR-01, incluindo riscos psicossociais: visita técnica, inventário de riscos e plano de ação, com responsável técnico habilitado. Peça seu orçamento pelo WhatsApp (11) 99191-6177.",
    "PGR – Programa de Gerenciamento de Riscos", "NR-01 · antigo PPRA",
    "Identificamos os perigos de cada função da sua empresa e entregamos um plano de ação claro, com prazos e responsáveis — feito por responsável técnico habilitado.",
    "Olá, ELST! Gostaria de um orçamento de PGR.", "Solicitar orçamento de PGR",
    ("O que é", "O documento-base da segurança da sua empresa",
     ["O PGR é exigido pela NR-01 e substituiu o antigo PPRA. Ele reúne todos os riscos ocupacionais — físicos, químicos, biológicos, ergonômicos, de acidentes e psicossociais — e define as medidas para eliminá-los ou controlá-los.",
      'É a partir dele que são feitos o <a class="txt-l" href="/pcmso/">PCMSO</a>, as <a class="txt-l" href="/ordem-de-servico/">Ordens de Serviço</a> e os eventos de <a class="txt-l" href="/esocial-sst/">SST do eSocial</a>. Um PGR bem feito evita multas na fiscalização, reduz acidentes e protege a empresa em ações trabalhistas.'],
     "Quem precisa de PGR?",
     ["Toda empresa com empregados registrados (CLT)", "Construção civil, indústria, mineração, siderurgia, hospitais, comércio e serviços",
      "Empresas que precisam enviar o S-2240 no eSocial", "MEI, ME e EPP de grau de risco 1 e 2 sem exposição a agentes nocivos podem ser dispensadas — analisamos o seu caso"]),
    ("Tudo o que a NR-01 exige, pronto para a fiscalização",
     ["<b>Inventário de riscos</b> por função e setor, com classificação de cada risco", "<b>Plano de ação</b> com medidas, cronograma e responsáveis",
      "<b>Visita técnica</b> na sua empresa", "<b>Riscos psicossociais</b> avaliados conforme a atualização da NR-01",
      "<b>Base para o PCMSO</b> e para o S-2240 do eSocial", "<b>Assinatura</b> de responsável técnico habilitado"]),
    ("Do primeiro contato ao PGR entregue", [("Orçamento", "Você informa o número de funcionários e as atividades. Enviamos a proposta sem compromisso."),
        ("Visita técnica", "Nosso técnico avalia cada ambiente, função e processo da empresa."),
        ("Elaboração", "Montamos o inventário de riscos e o plano de ação sob medida."),
        ("Entrega e suporte", "Entregamos o PGR assinado e acompanhamos as revisões e o eSocial.")]),
    FAQ_PGR, "Sua empresa com o PGR em dia.", "Elaboração de PGR (NR-01)"))

# ---------- PCMSO ----------
FAQ_PCMSO = [
    ("Qual a diferença entre PGR e PCMSO?", "O PGR identifica e controla os riscos do ambiente de trabalho. O PCMSO, elaborado a partir do PGR, define os exames médicos de cada função para acompanhar a saúde dos trabalhadores expostos a esses riscos."),
    ("Qual a validade do ASO?", "O ASO não tem uma validade fixa: ele vale até o próximo exame periódico previsto no PCMSO para aquela função, conforme os riscos e as regras da NR-07."),
    ("Toda empresa precisa de PCMSO?", "Em regra, sim. MEI, ME e EPP de grau de risco 1 e 2 sem exposição a riscos ocupacionais podem ser dispensadas de elaborar o documento, mas continuam obrigadas a realizar os exames ocupacionais."),
    ("Quais exames fazem parte do PCMSO?", "Exame clínico admissional, periódico, de retorno ao trabalho, de mudança de risco ocupacional e demissional, além dos exames complementares indicados para os riscos de cada função."),
]
pages.append(service_page("/pcmso/", "PCMSO", "PCMSO – Programa de Controle Médico de Saúde Ocupacional (NR-07) | ELST",
    "Elaboração de PCMSO conforme a NR-07: exames por função, ASO e relatório analítico anual, integrado ao PGR e ao eSocial. Orçamento pelo WhatsApp (11) 99191-6177.",
    "PCMSO – Programa de Controle Médico de Saúde Ocupacional", "NR-07",
    "Definimos os exames de cada função e sua periodicidade, para acompanhar a saúde da sua equipe e manter a empresa em dia com a NR-07 e o eSocial.",
    "Olá, ELST! Gostaria de um orçamento de PCMSO.", "Solicitar orçamento de PCMSO",
    ("O que é", "A saúde da equipe acompanhada de perto",
     ['O PCMSO é o programa médico exigido pela NR-07. Ele é elaborado a partir dos riscos identificados no <a class="txt-l" href="/pgr/">PGR</a> e define quais exames cada trabalhador deve fazer e com qual frequência.',
      'Os resultados geram o ASO (Atestado de Saúde Ocupacional) e as informações do evento S-2220 no <a class="txt-l" href="/esocial-sst/">eSocial</a>. Com o PCMSO em dia, a empresa previne doenças ocupacionais e evita autuações.'],
     "Quem precisa de PCMSO?",
     ["Toda empresa com empregados registrados (CLT)", "Empresas que precisam enviar o S-2220 no eSocial",
      "Empresas com trabalhadores expostos a ruído, produtos químicos, poeiras, agentes biológicos e outros riscos",
      "MEI, ME e EPP de grau de risco 1 e 2 podem ter regras simplificadas — analisamos o seu caso"]),
    ("Programa completo, integrado ao PGR",
     ["<b>Exames por função</b>, definidos conforme os riscos do PGR", "<b>Admissional, periódico, retorno, mudança de risco e demissional</b>",
      "<b>Emissão de ASO</b> para cada exame", "<b>Relatório analítico anual</b> exigido pela NR-07",
      "<b>Informações para o S-2220</b> do eSocial", "<b>Acompanhamento</b> ao longo de todo o ano"]),
    ("Do primeiro contato ao PCMSO entregue", PASSOS_PADRAO("PCMSO")),
    FAQ_PCMSO, "A saúde da sua equipe em dia.", "Elaboração de PCMSO (NR-07)"))

# ---------- LTCAT ----------
FAQ_LTCAT = [
    ("Qual a diferença entre PGR e LTCAT?", "O PGR é o programa de gestão de todos os riscos da empresa, exigido pela NR-01. O LTCAT é um laudo previdenciário que avalia a exposição a agentes nocivos para fins de aposentadoria especial. Um não substitui o outro."),
    ("Quem pode assinar o LTCAT?", "Somente médico do trabalho ou engenheiro de segurança do trabalho, conforme a legislação previdenciária."),
    ("O LTCAT tem validade?", "Não há um prazo fixo, mas o laudo deve ser atualizado sempre que houver mudanças no ambiente, nos processos, nos equipamentos ou na legislação."),
    ("Para que serve o LTCAT no eSocial?", "Ele é a base técnica para informar as condições ambientais de trabalho no evento S-2240 e para emitir o PPP (Perfil Profissiográfico Previdenciário)."),
]
pages.append(service_page("/ltcat/", "LTCAT", "LTCAT – Laudo Técnico das Condições Ambientais do Trabalho | ELST",
    "Elaboração de LTCAT para PPP, S-2240 e aposentadoria especial, assinado por profissional habilitado. Orçamento pelo WhatsApp (11) 99191-6177.",
    "LTCAT – Laudo Técnico das Condições Ambientais do Trabalho", "Previdência",
    "Avaliamos a exposição dos trabalhadores a agentes nocivos e entregamos o laudo que fundamenta o PPP, o S-2240 e a aposentadoria especial — prevenindo passivos previdenciários.",
    "Olá, ELST! Gostaria de um orçamento de LTCAT.", "Solicitar orçamento de LTCAT",
    ("O que é", "O laudo que protege a empresa perante o INSS",
     ["O LTCAT é exigido pela legislação previdenciária (Lei 8.213/91) para comprovar se os trabalhadores estão expostos a agentes nocivos à saúde — como ruído, calor, produtos químicos e agentes biológicos.",
      'Ele é a base para o PPP, para o evento S-2240 do <a class="txt-l" href="/esocial-sst/">eSocial</a> e para o recolhimento correto do adicional da aposentadoria especial. Um LTCAT errado ou desatualizado pode gerar cobranças retroativas do INSS.'],
     "Quem precisa de LTCAT?",
     ["Empresas com trabalhadores expostos a agentes físicos, químicos ou biológicos", "Empresas que precisam emitir PPP ou enviar o S-2240",
      "Indústria, mineração, siderurgia, construção civil, hospitais e laboratórios", "Empresas que querem prevenir passivos previdenciários"]),
    ("Laudo técnico completo e fundamentado",
     ["<b>Avaliação de agentes</b> físicos, químicos e biológicos", "<b>Enquadramento</b> para aposentadoria especial",
      "<b>Base para o PPP</b> e para o S-2240", "<b>Medições e avaliações</b> conforme a metodologia exigida",
      "<b>Assinatura</b> de profissional legalmente habilitado", "<b>Atualização</b> quando houver mudanças na empresa"]),
    ("Do primeiro contato ao LTCAT entregue", [("Orçamento", "Você informa as atividades e o número de funcionários. Enviamos a proposta sem compromisso."),
        ("Visita técnica", "Avaliamos os ambientes e os agentes a que cada função está exposta."),
        ("Elaboração", "Elaboramos o laudo com o enquadramento de cada função."),
        ("Entrega e suporte", "Entregamos o LTCAT assinado e apoiamos o PPP e o S-2240.")]),
    FAQ_LTCAT, "Sua empresa protegida perante o INSS.", "Elaboração de LTCAT"))

# ---------- Ordem de Serviço ----------
FAQ_OS = [
    ("A Ordem de Serviço de segurança é obrigatória?", "Sim. A CLT (art. 157) e a NR-01 determinam que a empresa informe os trabalhadores sobre os riscos da função e as medidas de prevenção. A Ordem de Serviço é a forma mais segura de formalizar isso."),
    ("Precisa de uma OS para cada funcionário?", "A OS é elaborada por função, e cada trabalhador assina a da sua função, comprovando que recebeu as orientações."),
    ("Quando a Ordem de Serviço deve ser atualizada?", "Sempre que o PGR for revisado, quando houver mudança de função, de processo ou de equipamentos, ou quando surgirem novos riscos."),
    ("A OS protege a empresa em processos trabalhistas?", "Sim. A OS assinada comprova que o trabalhador foi informado sobre os riscos e as medidas de prevenção, o que fortalece a defesa da empresa."),
]
pages.append(service_page("/ordem-de-servico/", "Ordem de Serviço", "Ordem de Serviço de Segurança do Trabalho (NR-01) | ELST",
    "Elaboração de Ordens de Serviço de segurança do trabalho por função, com riscos, medidas e EPIs, prontas para assinatura. Orçamento pelo WhatsApp (11) 99191-6177.",
    "Ordem de Serviço de Segurança do Trabalho", "NR-01 – Ordem de Serviço",
    "Formalizamos a ciência de cada colaborador sobre os riscos da função e as medidas de prevenção — um documento simples que protege a empresa.",
    "Olá, ELST! Gostaria de um orçamento de Ordem de Serviço.", "Solicitar orçamento de OS",
    ("O que é", "A prova de que sua equipe foi orientada",
     ['A Ordem de Serviço (OS) de segurança informa ao trabalhador os riscos da sua função, os cuidados que deve tomar, os EPIs obrigatórios e os procedimentos em caso de acidente. Ela é elaborada a partir do <a class="txt-l" href="/pgr/">PGR</a>.',
      "Assinada pelo colaborador, a OS comprova que a empresa cumpriu o dever de informar previsto na CLT e na NR-01 — e é um dos primeiros documentos pedidos em fiscalizações e processos."],
     "Quem precisa de Ordem de Serviço?",
     ["Toda empresa com empregados registrados (CLT)", "Empresas em fase de admissão de novos colaboradores",
      "Empresas que revisaram o PGR ou mudaram processos", "Empresas que querem reduzir riscos em processos trabalhistas"]),
    ("Ordens de Serviço prontas para assinatura",
     ["<b>Uma OS por função</b>, alinhada ao PGR", "<b>Riscos da atividade</b> e medidas de prevenção",
      "<b>EPIs obrigatórios</b> de cada função", "<b>Procedimentos</b> em caso de acidente",
      "<b>Proibições e responsabilidades</b> do trabalhador", "<b>Modelo pronto</b> para coleta de assinaturas"]),
    ("Do primeiro contato às OS entregues", PASSOS_PADRAO("conjunto de Ordens de Serviço")),
    FAQ_OS, "Sua equipe orientada e a empresa protegida.", "Elaboração de Ordem de Serviço de segurança"))

# ---------- eSocial SST ----------
FAQ_ES = [
    ("Quais são os eventos de SST do eSocial?", "São três: S-2210 (Comunicação de Acidente de Trabalho – CAT), S-2220 (Monitoramento da Saúde do Trabalhador, com os exames do PCMSO) e S-2240 (Condições Ambientais do Trabalho – Agentes Nocivos)."),
    ("Quais são os prazos dos eventos de SST?", "Cada evento tem um prazo próprio definido pelo eSocial — a CAT (S-2210), por exemplo, deve ser comunicada logo após o acidente. Acompanhamos os prazos de cada evento para que nada seja enviado com atraso."),
    ("Minha contabilidade não pode enviar esses eventos?", "Pode enviar, mas as informações precisam vir de documentos técnicos corretos (PGR, PCMSO e LTCAT). Nós fornecemos as informações ou fazemos o envio, em parceria com o RH e a contabilidade."),
]
pages.append(service_page("/esocial-sst/", "eSocial SST", "eSocial SST – Eventos S-2210, S-2220 e S-2240 | ELST",
    "Envio dos eventos de SST do eSocial (S-2210, S-2220 e S-2240) no prazo e alinhados ao PGR, PCMSO e LTCAT. Orçamento pelo WhatsApp (11) 99191-6177.",
    "eSocial SST – Eventos de Segurança e Saúde no Trabalho", "S-2210 · S-2220 · S-2240",
    "Enviamos os eventos de SST no prazo e de acordo com os seus programas, evitando multas e trazendo tranquilidade ao RH e à contabilidade.",
    "Olá, ELST! Gostaria de um orçamento de eSocial SST.", "Solicitar orçamento de eSocial",
    ("O que é", "Os dados de SST enviados ao governo, sem erros",
     ['Desde a implantação do eSocial, as informações de segurança e saúde no trabalho são enviadas eletronicamente ao governo. Elas precisam estar de acordo com o <a class="txt-l" href="/pgr/">PGR</a>, o <a class="txt-l" href="/pcmso/">PCMSO</a> e o <a class="txt-l" href="/ltcat/">LTCAT</a> da empresa.',
      "Informações enviadas fora do prazo ou incoerentes com os documentos podem gerar multas e problemas na fiscalização e no INSS."],
     "Quem precisa enviar?",
     ["Toda empresa com empregados registrados (CLT)", "Empresas que tiveram acidente de trabalho (S-2210)",
      "Empresas que realizam exames ocupacionais (S-2220)", "Empresas com trabalhadores expostos a agentes nocivos (S-2240)"]),
    ("Os três eventos de SST, no prazo",
     ["<b>S-2210</b> · Comunicação de Acidente de Trabalho (CAT)", "<b>S-2220</b> · Monitoramento da Saúde do Trabalhador",
      "<b>S-2240</b> · Condições Ambientais do Trabalho", "<b>Conferência</b> com PGR, PCMSO e LTCAT",
      "<b>Integração</b> com o RH e a contabilidade", "<b>Acompanhamento</b> de prazos e pendências"]),
    ("Como cuidamos do seu eSocial SST", [("Diagnóstico", "Verificamos os documentos de SST e a situação atual dos envios."),
        ("Ajustes", "Corrigimos inconsistências entre os documentos e os eventos."),
        ("Envio", "Enviamos ou preparamos os eventos S-2210, S-2220 e S-2240."),
        ("Acompanhamento", "Monitoramos prazos e novas informações mês a mês.")]),
    FAQ_ES, "eSocial SST sem dor de cabeça.", "Envio de eventos de SST no eSocial"))

# ---------- Treinamentos de NR ----------
# Catálogo da plataforma (lista enviada pelo cliente em 12/2026). Resumos gerais, sem carga horária.
CURSOS = [
    ("nr-05", "NR 05", "CIPA", "Formação dos membros da CIPA e do designado: investigação de acidentes, mapa de riscos, inspeções e prevenção do assédio."),
    ("nr-06", "NR 06", "EPI – Equipamentos de Proteção Individual", "Uso correto, guarda, higienização e conservação dos EPIs, com as responsabilidades da empresa e do trabalhador."),
    ("nr-07", "NR 07", "Primeiros Socorros", "Como agir em uma emergência até a chegada do socorro especializado: avaliação da vítima, sangramentos, queimaduras, desmaios e reanimação."),
    ("nr-10", "NR 10", "Segurança em Eletricidade", "Para quem trabalha em instalações elétricas ou perto delas: riscos elétricos, medidas de controle, desenergização e primeiros socorros."),
    ("nr-10-sep", "NR 10", "SEP – Sistema Elétrico de Potência", "Curso complementar para quem atua em geração, transmissão e distribuição de energia elétrica."),
    ("nr-11", "NR 11", "Transporte, Movimentação, Armazenagem e Manuseio de Materiais", "Boas práticas para movimentar, armazenar e manusear materiais com segurança, manualmente ou com equipamentos."),
    ("nr-11-empilhadeira", "NR 11", "Operação com Empilhadeira", "Operação segura da empilhadeira, inspeção do equipamento, estabilidade e movimentação de cargas."),
    ("nr-11-ponte-rolante", "NR 11", "Operação com Ponte Rolante", "Operação segura da ponte rolante, inspeção, amarração e sinalização de cargas."),
    ("nr-12", "NR 12", "Máquinas e Equipamentos", "Riscos das máquinas, dispositivos de segurança e procedimentos seguros de operação e manutenção."),
    ("nr-13", "NR 13", "Operador de Caldeiras e Vasos de Pressão", "Funcionamento, operação segura, riscos e prevenção de acidentes com caldeiras e vasos de pressão."),
    ("nr-17", "NR 17", "Ergonomia", "Postura, organização do trabalho, mobiliário e pausas para prevenir dores, lesões e afastamentos."),
    ("nr-18", "NR 18", "Construção Civil", "Riscos do canteiro de obras e as medidas de prevenção para trabalhadores da indústria da construção."),
    ("nr-18-pta", "NR 18", "PTA – Plataforma de Trabalho Aéreo", "Operação segura de plataformas elevatórias: inspeção, limites de carga e prevenção de quedas e tombamentos."),
    ("nr-18-balancim", "NR 18 · Anexo I", "Operador de Balancim", "Montagem, inspeção e uso seguro do balancim (andaime suspenso), com os sistemas de proteção contra quedas."),
    ("nr-20", "NR 20", "Inflamáveis e Combustíveis", "Riscos de incêndio e explosão, armazenamento e manuseio seguro e resposta a emergências."),
    ("nr-22", "NR 22", "Segurança e Saúde Ocupacional na Mineração", "Riscos típicos das atividades de mineração e as medidas de prevenção e controle."),
    ("nr-23", "NR 23", "Proteção Contra Incêndios", "Prevenção e combate a princípios de incêndio, uso de extintores, rotas de fuga e abandono de área."),
    ("nr-25", "NR 25", "Resíduos Industriais", "Identificação, manuseio, armazenamento e destinação segura dos resíduos industriais."),
    ("nr-26", "NR 26", "Sinalização de Segurança", "Cores e símbolos de segurança, rotulagem e fichas de segurança de produtos químicos no ambiente de trabalho."),
    ("nr-32", "NR 32", "Segurança em Serviços de Saúde", "Riscos biológicos, químicos e com perfurocortantes em hospitais, clínicas e laboratórios, e as medidas de proteção."),
    ("nr-33", "NR 33", "Espaço Confinado", "Para trabalhadores autorizados, vigias e supervisores de entrada: riscos, monitoramento da atmosfera e resgate."),
    ("nr-34-trabalho-a-quente", "NR 34", "Trabalho a Quente", "Soldagem, corte e outras atividades com chama ou faísca: riscos de incêndio, permissão de trabalho e prevenção."),
    ("nr-34-eletroportateis", "NR 34", "Ferramentas Eletroportáteis", "Uso, inspeção e manutenção seguros de lixadeiras, esmerilhadeiras, furadeiras e outras ferramentas portáteis."),
    ("nr-35", "NR 35", "Trabalho em Altura", "Para atividades acima de 2 metros do nível inferior com risco de queda: análise de risco, EPIs, sistemas de proteção e emergência."),
    ("nr-38", "NR 38", "Limpeza Urbana e Manejo de Resíduos Sólidos", "Segurança nas atividades de coleta, varrição e manejo de resíduos, com os riscos e cuidados de cada função."),
    ("escavadeira", "Equipamentos", "Operação com Escavadeira e Retroescavadeira", "Operação segura, inspeção do equipamento, estabilidade e cuidados na área de trabalho."),
    ("loto", "LOTO", "Bloqueio e Etiquetagem de Energias Perigosas", "Como isolar, bloquear e sinalizar as fontes de energia antes da manutenção e limpeza de máquinas e equipamentos."),
    ("ler-dort", "Ergonomia", "Ergonomia e Prevenção de LER/DORT", "Como prevenir lesões por esforço repetitivo com postura adequada, pausas, organização do trabalho e exercícios."),
    ("assedio", "Saúde mental", "Prevenção ao Assédio no Ambiente de Trabalho", "O que é assédio moral e sexual, como identificar, prevenir e onde denunciar."),
]
DEDICADAS = {"nr-10": "/treinamentos-nr/nr-10/", "nr-35": "/treinamentos-nr/nr-35/"}
cards = ""
for slug, n, nome, d in CURSOS:
    extra = f' <a class="txt-l" href="{DEDICADAS[slug]}">Página completa da {n} →</a>' if slug in DEDICADAS else ""
    cards += (f'<div class="card nr" id="{slug}"><div class="n">{n}</div><h3>{nome}</h3>'
              f'<details><summary>Ver mais sobre o curso</summary><p>{d}{extra}</p>'
              f'<a class="btn btn-o btn-sm" href="{wa(f"Olá, ELST! Gostaria de um orçamento do treinamento {n} – {nome}.")}" target="_blank" rel="noopener">Pedir orçamento →</a></details></div>')
MSG_CURSO = "Olá, ELST! Procuro um treinamento que não encontrei no site."
nao_achou = f'<div class="ask"><div><h3>Não encontrou o treinamento que procura?</h3><p>Trabalhamos com todas as NRs. Fale com a gente pelo WhatsApp e montamos o treinamento para a sua equipe.</p></div><a class="btn btn-wa" href="{wa(MSG_CURSO)}" target="_blank" rel="noopener">{WA_SVG}Falar no WhatsApp</a></div>'
FAQ_TR = [
    ("Treinamento de NR online é válido?", "Sim. A NR-01 permite a modalidade a distância para o conteúdo teórico, desde que cumpridos os requisitos da norma. Quando a NR exige parte prática, ela é feita presencialmente."),
    ("O certificado é válido para fiscalização?", "Sim. O certificado traz o nome do trabalhador, o conteúdo programático, a carga horária, a data, o local e a assinatura do responsável técnico, como exige a NR-01."),
    ("Vocês fazem treinamento na minha empresa?", "Sim. Os treinamentos presenciais podem ser realizados na sede da sua empresa, com turmas fechadas."),
    ("De quanto em quanto tempo é preciso reciclar?", "Cada NR define a sua periodicidade de reciclagem. Também é preciso reciclar em situações como mudança de função, de procedimentos ou retorno de afastamento prolongado. Informamos o prazo de cada treinamento e avisamos quando a reciclagem estiver próxima."),
]
pages.append(dict(path="/treinamentos-nr/", crumbs=[("Treinamentos de NR", "/treinamentos-nr/")],
    title="Treinamentos de NR Online e Presenciais com Certificado | ELST",
    desc="Treinamentos de NR online e presenciais com certificado: NR 05 – CIPA, 06, 07, 10, 11, 12, 13, 17, 18, 20, 22, 23, 25, 26, 32, 33, 34, 35, 38, LOTO e mais. Orçamento pelo WhatsApp.",
    h1="Treinamentos de NR online e presenciais", tag="Com certificado",
    sub="Capacitação em todas as Normas Regulamentadoras para a sua equipe, na nossa plataforma online ou presencialmente na sua empresa — com certificado válido e responsável técnico.",
    wa="Olá, ELST! Gostaria de um orçamento de treinamentos de NR.", cta="Solicitar orçamento de treinamento",
    anchor="cursos", anchor_label="Ver os cursos", faqs=FAQ_TR, service="Treinamentos de Normas Regulamentadoras",
    sections=[
        f'''<section class="sec">
  <div class="wrap grid2">
    <div><span class="eyebrow">Modalidades</span><h2>Online, presencial ou os dois</h2>
    <p><b>Online:</b> plataforma própria, disponível 24 horas. O colaborador estuda no seu ritmo, pelo celular ou computador, e recebe certificado válido, emitido no tempo combinado com a sua empresa.</p>
    <p style="margin-top:14px"><b>Presencial:</b> turmas na sua empresa, com instrutor qualificado e a parte prática exigida pelas NRs.</p></div>
    <div class="box"><h3>Por que treinar com a ELST</h3>{ck(["Certificado com conteúdo programático, carga horária e responsável técnico", "Mais de 8.000 logins na nossa plataforma de cursos", "Turmas fechadas na sua empresa", "Estudo no ritmo de cada colaborador, 24 horas por dia"])}</div>
  </div>
</section>''',
        f'''<section class="sec alt" id="cursos">
  <div class="wrap"><span class="eyebrow">Cursos</span><h2>Treinamentos disponíveis</h2><p style="max-width:70ch;margin-bottom:18px">Estes são os treinamentos disponíveis na nossa plataforma. Toque em "Ver mais sobre o curso" para ler o resumo e pedir o orçamento.</p><div class="cards">{cards}</div>{nao_achou}</div>
</section>''',
        sec_faq("Perguntas frequentes sobre treinamentos", FAQ_TR), sec_related("/treinamentos-nr/"),
        sec_final("Sua equipe capacitada e certificada.", "Olá, ELST! Gostaria de um orçamento de treinamentos de NR.")]))

def nr_page(slug, n, nome, h1, title, desc, sub, intro, publico, conteudo, faqs, service):
    path = f"/treinamentos-nr/{slug}/"
    msg = f"Olá, ELST! Gostaria de um orçamento do treinamento {n} – {nome}."
    return dict(path=path, crumbs=[("Treinamentos de NR", "/treinamentos-nr/"), (n, path)], title=title, desc=desc, h1=h1, tag=n,
        sub=sub, wa=msg, cta=f"Solicitar orçamento da {n}", anchor="o-que-e", anchor_label=f"Entenda a {n}", faqs=faqs, service=service,
        sections=[sec_intro("O que é", intro[0], intro[1], "Quem precisa fazer?", publico, id_="o-que-e"),
                  sec_list("Conteúdo", "O que o treinamento aborda", conteudo),
                  f'''<section class="sec">
  <div class="wrap"><span class="eyebrow">Modalidades</span><h2>Online e presencial</h2>
  <p style="max-width:70ch">O conteúdo teórico pode ser feito na nossa plataforma online, no ritmo de cada colaborador. Quando a norma exige parte prática, ela é feita presencialmente, inclusive na sede da sua empresa. O trabalhador recebe certificado válido, com carga horária, conteúdo programático e responsável técnico, emitido no tempo combinado com a sua empresa.</p>
  <p style="margin-top:18px"><a class="txt-l" href="/treinamentos-nr/">Ver todos os treinamentos de NR →</a></p></div>
</section>''',
                  sec_faq(f"Perguntas frequentes sobre a {n}", faqs),
                  sec_final(f"Sua equipe certificada na {n}.", msg)])

FAQ_35 = [
    ("De quanto em quanto tempo renovar a NR 35?", "A NR 35 exige reciclagem periódica e também em situações como mudança nos procedimentos ou retorno de afastamento prolongado. Informamos o prazo e avisamos quando a reciclagem estiver próxima."),
    ("NR 35 pode ser feita online?", "O conteúdo teórico pode ser feito a distância. A parte prática é feita presencialmente, inclusive na sua empresa."),
    ("A partir de que altura a NR 35 é obrigatória?", "Para toda atividade executada acima de 2 metros do nível inferior, onde haja risco de queda."),
]
pages.append(nr_page("nr-35", "NR 35", "Trabalho em altura", "Treinamento NR 35 – Trabalho em Altura",
    "Treinamento NR 35 – Trabalho em Altura com Certificado | ELST",
    "Curso NR 35 de trabalho em altura com certificado, teórico e prático, online e presencial, inclusive na sua empresa. Orçamento pelo WhatsApp (11) 99191-6177.",
    "Capacitação obrigatória para quem trabalha acima de 2 metros com risco de queda — teórica e prática, com certificado válido.",
    ("Segurança para quem trabalha nas alturas",
     ["A NR 35 estabelece os requisitos para o trabalho em altura: toda atividade executada acima de 2 metros do nível inferior, onde haja risco de queda. Antes de trabalhar em altura, o colaborador precisa ser capacitado e considerado apto.",
      "Quedas de altura estão entre as principais causas de acidentes graves e fatais no Brasil. O treinamento é a primeira linha de prevenção — e um dos itens mais verificados na fiscalização."]),
    ["Trabalhadores da construção civil, montagem e manutenção", "Eletricistas, telhadistas, pintores e instaladores",
     "Equipes de montagem de estruturas e eventos", "Qualquer atividade acima de 2 metros com risco de queda"],
    ["<b>Normas e regulamentos</b> aplicáveis ao trabalho em altura", "<b>Análise de risco</b> e condições impeditivas",
     "<b>Riscos potenciais</b> e medidas de prevenção e controle", "<b>Sistemas, equipamentos e procedimentos</b> de proteção coletiva",
     "<b>EPIs</b> para trabalho em altura: seleção, inspeção, conservação e limitação de uso", "<b>Acidentes típicos</b>, condutas em emergência e noções de resgate e primeiros socorros"],
    FAQ_35, "Treinamento NR 35 – Trabalho em Altura"))

FAQ_10 = [
    ("Qual a diferença entre NR 10 básico e SEP?", "O curso básico é para quem trabalha com instalações elétricas em geral. Quem atua no Sistema Elétrico de Potência (SEP) — geração, transmissão e distribuição de energia — precisa também do curso complementar."),
    ("De quanto em quanto tempo renovar a NR 10?", "A NR 10 exige reciclagem periódica e também em situações como troca de função ou de empresa, retorno de afastamento prolongado ou mudanças significativas nas instalações. Informamos o prazo e avisamos quando a reciclagem estiver próxima."),
    ("Quem precisa fazer NR 10?", "Todos os trabalhadores que realizam atividades em instalações elétricas ou que trabalham nas proximidades delas, inclusive em serviços de manutenção."),
    ("NR 10 pode ser feita online?", "O conteúdo teórico pode ser feito a distância. Atividades práticas, quando exigidas, são feitas presencialmente."),
]
pages.append(nr_page("nr-10", "NR 10", "Eletricidade", "Treinamento NR 10 – Segurança em Eletricidade",
    "Curso NR 10 – Segurança em Instalações e Serviços em Eletricidade | ELST",
    "Curso NR 10 com certificado: básico, complementar SEP e reciclagem. Online e presencial. Orçamento pelo WhatsApp (11) 99191-6177.",
    "Capacitação obrigatória para quem trabalha com instalações elétricas — curso básico, complementar SEP e reciclagem, com certificado válido.",
    ("Prevenção de choques, arcos elétricos e incêndios",
     ["A NR 10 estabelece os requisitos para garantir a segurança de quem trabalha com eletricidade, direta ou indiretamente. Ela exige que esses trabalhadores sejam capacitados e autorizados pela empresa.",
      "O curso ensina a identificar os riscos elétricos, aplicar as medidas de controle e agir em emergências — protegendo a equipe e evitando acidentes graves."]),
    ["Eletricistas e técnicos em eletricidade", "Equipes de manutenção predial e industrial",
     "Trabalhadores que atuam próximo a instalações elétricas", "Profissionais do Sistema Elétrico de Potência (SEP), com o complementar"],
    ["<b>Introdução à segurança</b> com eletricidade", "<b>Riscos em instalações</b> e serviços com eletricidade",
     "<b>Medidas de controle</b> do risco elétrico e desenergização", "<b>Equipamentos de proteção</b> coletiva e individual",
     "<b>Proteção e combate a incêndios</b> e acidentes de origem elétrica", "<b>Primeiros socorros</b> e responsabilidades"],
    FAQ_10, "Treinamento NR 10 – Segurança em Eletricidade"))

# ---------- Sobre ----------
# Feita com o que já temos. Quando o cliente mandar ano de fundação, cidade/região, história e fotos, completar aqui.
VALORES = [("Fidelidade", "Relacionamento de longo prazo, com acompanhamento a cada renovação, admissão e mudança de risco."),
           ("Honestidade", "Recomendamos apenas o que sua empresa realmente precisa, com transparência em cada etapa."),
           ("Seriedade", "Prazos cumpridos, responsável técnico habilitado e documentação devidamente assinada.")]
val_cards = "".join(f'<div class="card"><div class="n">{i+1:02d}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(VALORES))
o_que = "".join(f'<a href="{u}">{n}</a>' for u, n in SERVICOS + TREINOS[:1])
pages.append(dict(path="/sobre/", crumbs=[("Sobre a ELST", "/sobre/")],
    title="Sobre a ELST – Consultoria em Segurança e Medicina do Trabalho",
    desc="Conheça a ELST: consultoria em Segurança e Medicina do Trabalho, com PGR, PCMSO, LTCAT, eSocial SST e treinamentos de todas as NRs. Mais de 8.000 logins na nossa plataforma de cursos.",
    h1="Sobre a ELST", tag="Consultoria em SST",
    sub="Somos uma consultoria em Segurança e Medicina do Trabalho. Cuidamos dos programas, laudos e treinamentos da sua empresa para que ela fique em conformidade com as NRs — do primeiro contato à fiscalização.",
    wa="Olá, ELST! Gostaria de conhecer melhor os serviços da ELST.", cta="Falar com a ELST",
    anchor="quem-somos", anchor_label="Conheça a ELST", faqs=None,
    sections=[
        sec_intro("Quem somos", "Seriedade técnica em cada entrega",
            ["A ELST Consultoria e Treinamentos é especializada em Segurança e Medicina do Trabalho. Elaboramos os programas e laudos exigidos por lei, enviamos os eventos de SST do eSocial e capacitamos equipes em treinamentos online e presenciais.",
             "Atendemos de pequenos comércios a indústrias com mais de mil colaboradores, inclusive em eventos de grande porte. Trabalhamos com todas as NRs."],
            "A ELST em destaque",
            ["Mais de 8.000 logins na nossa plataforma de cursos", "Todas as NRs: programas, laudos e treinamentos",
             "Todos os setores: indústria, construção, saúde, comércio, eventos e outros", "Responsável técnico habilitado em cada entrega",
             "Online e presencial, inclusive na sede da sua empresa"], id_="quem-somos"),
        f'''<section class="sec alt">
  <div class="wrap"><span class="eyebrow">Nossos valores</span><h2>O que guia o nosso trabalho</h2><div class="cards">{val_cards}</div></div>
</section>''',
        f'''<section class="sec">
  <div class="wrap"><span class="eyebrow">O que fazemos</span><h2>Toda a SST da sua empresa em um só parceiro</h2><p style="max-width:70ch;margin-bottom:18px">PGR (antigo PPRA), PCMSO, LTCAT, APR, Ordem de Serviço, eSocial SST e treinamentos de todas as NRs. Conheça cada serviço:</p><div class="more">{o_que}</div></div>
</section>''',
        sec_final("Vamos cuidar da SST da sua empresa?", "Olá, ELST! Gostaria de um orçamento de segurança e medicina do trabalho.")]))

# ---------- Dúvidas frequentes ----------
GRUPOS = [
    ("PGR – Gerenciamento de riscos", "/pgr/", "PGR", FAQ_PGR),
    ("PCMSO, exames e ASO", "/pcmso/", "PCMSO", FAQ_PCMSO + [
        ("Quando o exame demissional pode ser dispensado?", "A NR-07 permite dispensar o exame demissional em alguns casos, de acordo com a data do último exame ocupacional e o grau de risco da empresa. Verificamos se isso se aplica ao seu caso."),
        ("O que é o relatório analítico do PCMSO?", "É um relatório anual, elaborado pelo médico responsável, que resume os exames realizados e os resultados alterados, ajudando a avaliar a eficácia das medidas de prevenção.")]),
    ("LTCAT e aposentadoria especial", "/ltcat/", "LTCAT", FAQ_LTCAT + [
        ("O que é o PPP?", "O Perfil Profissiográfico Previdenciário é um documento com o histórico de trabalho e de exposição a agentes nocivos de cada trabalhador, usado pelo INSS para analisar a aposentadoria especial.")]),
    ("Ordem de Serviço", "/ordem-de-servico/", "Ordem de Serviço", FAQ_OS),
    ("eSocial SST", "/esocial-sst/", "eSocial SST", FAQ_ES),
    ("Treinamentos e certificados", "/treinamentos-nr/", "treinamentos de NR", FAQ_TR),
    ("NR 35 – Trabalho em altura", "/treinamentos-nr/nr-35/", "NR 35", FAQ_35),
    ("NR 10 – Eletricidade", "/treinamentos-nr/nr-10/", "NR 10", FAQ_10),
]
seen, all_faqs, blocks, idx = set(), [], "", ""
for i, (g, url, nome, faqs) in enumerate(GRUPOS):
    uniq = [f for f in faqs if f[0] not in seen]
    seen.update(f[0] for f in uniq); all_faqs += uniq
    gid = f"g{i+1}"
    idx += f'<a href="#{gid}">{g}</a>'
    d = "".join(f'<details><summary>{q}</summary><p>{a} <a class="txt-l" href="{url}">Saiba mais sobre {nome} →</a></p></details>' for q, a in uniq)
    blocks += f'<div class="grp" id="{gid}"><h2>{g}</h2>{d}</div>'
pages.append(dict(path="/duvidas-frequentes/", crumbs=[("Dúvidas frequentes", "/duvidas-frequentes/")],
    title="Dúvidas Frequentes sobre Segurança e Medicina do Trabalho | ELST",
    desc="Respostas para as principais dúvidas sobre PGR, PCMSO, ASO, LTCAT, eSocial SST, Ordem de Serviço e treinamentos de NR (NR 35, NR 10 e outras).",
    h1="Dúvidas frequentes sobre Segurança e Medicina do Trabalho", tag=None,
    sub="Reunimos as perguntas que mais recebemos sobre PGR, PCMSO, LTCAT, eSocial e treinamentos de NR. Não encontrou a sua? Fale com a gente pelo WhatsApp.",
    wa="Olá, ELST! Tenho uma dúvida sobre segurança e medicina do trabalho.", cta="Tirar uma dúvida no WhatsApp",
    anchor="perguntas", anchor_label="Ver as perguntas", faqs=all_faqs,
    sections=[f'''<section class="sec alt faq" id="perguntas">
  <div class="wrap faq-hub">
    <nav class="faq-idx" aria-label="Temas">{idx}</nav>
    <div>{blocks}{ask_box()}</div>
  </div>
</section>''', sec_final("Sua empresa em dia com as NRs.", "Olá, ELST! Gostaria de um orçamento de segurança e medicina do trabalho.")]))

done = [page(p) for p in pages]
# sitemap
urls = ["/"] + done
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{DATE}</lastmod>\n  </url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
print("\n".join(done)); print(len(all_faqs), "perguntas na central")
