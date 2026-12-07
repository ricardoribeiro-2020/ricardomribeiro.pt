#!/usr/bin/env python3
"""Build the self-contained pages (styles and images are inlined).

template.html     -> index.html                 (home, Portuguese)
template.en.html  -> en/index.html              (home, English)
research_data.py  -> investigacao/index.html    (research, Portuguese)
                  -> en/research/index.html     (research, English)
"""
import base64
import pathlib
import re

import research_data as R

src = pathlib.Path(__file__).resolve().parent
root = src.parent
SITE = "https://www.ricardomribeiro.pt/"
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' "
           "rx='12' fill='%231f3447'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='30' font-weight='700' "
           "text-anchor='middle' fill='%23f2b705'%3ERR%3C/text%3E%3C/svg%3E")
FONTS = ("https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700"
         "&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap")


def include(match):
    name = match.group(1)
    if name.endswith(".css"):
        return (src / name).read_text(encoding="utf-8")
    mime = "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode((src / name).read_bytes()).decode()


def write(target, html):
    out = root / target
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r"\{\{([\w.-]+\.(?:jpg|png|css))\}\}", include, html), encoding="utf-8")
    print(out.relative_to(root), out.stat().st_size, "bytes")


# ---------------------------------------------------------------- research page

T = {
    "pt": dict(
        lang="pt-PT", path="investigacao/", home="../", other="../en/research/", other_label="EN", other_lang="en",
        other_aria="English version",
        title="Investigação — Ricardo Mendes Ribeiro",
        desc="Áreas de investigação, publicações científicas, projectos de investigação e afiliações de Ricardo Mendes Ribeiro.",
        skip="Saltar para o conteúdo", navlabel="Navegação principal",
        nav=[("Sobre", "#sobre"), ("Investigação", "#investigacao"), ("Divulgação", "#divulgacao"), ("Opinião", "#opiniao"),
             ("Contacto", "#contacto")],
        eyebrow="Investigação científica", h1="Publicações e projectos",
        lead="Física teórica do estado sólido: materiais bidimensionais e cálculos de primeiros princípios.",
        areas="Áreas de investigação", pubs="Publicações", pubs_id="publicacoes",
        pubs_intro='Uma selecção dos trabalhos publicados: apenas os mais relevantes ou recentes. O registo completo está no <a href="https://orcid.org/0000-0002-1485-6809">ORCID</a>.',
        other_pubs="Outras publicações", n_pubs="publicações",
        projects="Projectos de investigação", proj_id="projectos", proj_intro="Projectos com financiamento externo.",
        coordinator="Coordenador", ref="Ref.", funder="Financiamento",
        aff="Afiliações", aff_id="afiliacoes", member="Membro de", former="Anteriormente",
        months=["jan.", "fev.", "mar.", "abr.", "mai.", "jun.", "jul.", "ago.", "set.", "out.", "nov.", "dez."],
        since="desde", back="← Página inicial", top="Voltar ao topo ↑",
    ),
    "en": dict(
        lang="en", path="en/research/", home="../", other="../../investigacao/", other_label="PT", other_lang="pt",
        other_aria="Versão em português",
        title="Research — Ricardo Mendes Ribeiro",
        desc="Research areas, scientific publications, research projects and affiliations of Ricardo Mendes Ribeiro.",
        skip="Skip to content", navlabel="Main navigation",
        nav=[("About", "#about"), ("Research", "#research"), ("Outreach", "#outreach"), ("Opinion", "#opinion"),
             ("Contact", "#contact")],
        eyebrow="Scientific research", h1="Publications and projects",
        lead="Theoretical solid-state physics: two-dimensional materials and first-principles calculations.",
        areas="Main areas of research", pubs="Publications", pubs_id="publications",
        pubs_intro='A selection of published work: only the more relevant or recent. The full record is on <a href="https://orcid.org/0000-0002-1485-6809">ORCID</a>.',
        other_pubs="Other publications", n_pubs="publications",
        projects="Research projects", proj_id="projects", proj_intro="Projects with external financing.",
        coordinator="Coordinator", ref="Ref.", funder="Funding",
        aff="Affiliations", aff_id="affiliations", member="Member of", former="Formerly",
        months=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        since="since", back="← Home page", top="Back to top ↑",
    ),
}

ME = re.compile(r"(?:Ricardo|R\.)\s*(?:M\.|Mendes)?\s*Ribeiro")


def pub_li(p):
    links = "".join(f'<a href="{url}">{label}</a>' for label, url in p["links"].items())
    main = next(iter(p["links"].values()), None)
    title = f'<a href="{main}">{p["title"]}</a>' if main else p["title"]
    authors = ME.sub(lambda m: f"<b>{m.group(0)}</b>", p["authors"])
    return (f'      <li><span class="yr">{p["year"]}</span><div><p class="ti">{title}</p>'
            f'<p class="au">{authors}</p><p class="ref">{p["ref"]}{links}</p></div></li>')


def date(t, d):
    year, month, day = d
    if not month:
        return str(year)
    return (f"{day} " if day else "") + f'{t["months"][month - 1]} {year}'


def period(t, p):
    if "start" not in p:
        return ""
    if p.get("end"):
        return f'{date(t, p["start"])} – {date(t, p["end"])}'
    return f'{t["since"]} {date(t, p["start"])}' if p.get("open") else date(t, p["start"])


def proj_li(t, lang, p):
    tag = f'<span class="tag">{t["coordinator"]}</span>' if p.get("coordinator") else ""
    meta = []
    if p.get("ref"):
        meta.append(p["ref"] if p["ref"].startswith("Ref.") else f'{t["ref"]} {p["ref"]}')
    if p.get("funder"):
        meta.append(f'{t["funder"]}: {p["funder"][lang]}')
    meta_html = f'<p class="au">{" · ".join(meta)}</p>' if meta else ""
    return f'      <li><span class="when">{period(t, p)}</span><div><p class="ti">{p["title"]}{tag}</p>{meta_html}</div></li>'


def aff_li(lang, item):
    name, url, note = item
    label = f'<a href="{url}">{name}</a>' if url else name
    return f"        <li>{label}" + (f" <small>· {note[lang]}</small>" if note else "") + "</li>"


def research_page(lang):
    t = T[lang]
    nl = "\n"
    nav = nl.join(f'      <li><a href="{t["home"]}{href}">{label}</a></li>' for label, href in t["nav"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{t['path']}">
<link rel="canonical" href="{SITE}{t['path']}">
<link rel="alternate" hreflang="pt" href="{SITE}{T['pt']['path']}">
<link rel="alternate" hreflang="en" href="{SITE}{T['en']['path']}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<style>
{{{{style.css}}}}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>

<nav class="nav" aria-label="{t['navlabel']}">
  <div class="wrap">
    <a class="brand" href="{t['home']}">Ricardo Mendes Ribeiro</a>
    <ul>
{nav}
      <li><a class="lang" href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}" aria-label="{t['other_aria']}">{t['other_label']}</a></li>
    </ul>
  </div>
</nav>

<header class="pagehead" id="top">
  <div class="wrap">
    <p class="eyebrow">{t['eyebrow']}</p>
    <h1>{t['h1']}</h1>
    <p>{t['lead']} ORCID: <a href="https://orcid.org/0000-0002-1485-6809">0000-0002-1485-6809</a></p>
    <div class="subnav">
      <a href="#{t['pubs_id']}">{t['pubs']}</a>
      <a href="#{t['proj_id']}">{t['projects']}</a>
      <a href="#{t['aff_id']}">{t['aff']}</a>
    </div>
  </div>
</header>

<main id="main">

<section>
  <div class="wrap">
    <h2>{t['areas']}</h2>
    <ul class="topics" style="margin-top:28px;max-width:38em">
{nl.join(f"      <li>{a}</li>" for a in R.AREAS[lang])}
    </ul>
  </div>
</section>

<section id="{t['pubs_id']}" class="tinted">
  <div class="wrap">
    <h2>{t['pubs']}</h2>
    <p class="intro">{t['pubs_intro']}</p>
    <ul class="pubs">
{nl.join(pub_li(p) for p in R.SELECTED)}
    </ul>
    <details>
      <summary>{t['other_pubs']} <span>{R.OTHER[-1]['year']}–{R.OTHER[0]['year']} · {len(R.OTHER)} {t['n_pubs']}</span></summary>
      <ul class="pubs">
{nl.join(pub_li(p) for p in R.OTHER)}
      </ul>
    </details>
  </div>
</section>

<section id="{t['proj_id']}">
  <div class="wrap">
    <h2>{t['projects']}</h2>
    <p class="intro">{t['proj_intro']}</p>
    <ul class="pubs proj">
{nl.join(proj_li(t, lang, p) for p in R.PROJECTS)}
    </ul>
  </div>
</section>

<section id="{t['aff_id']}" class="tinted">
  <div class="wrap">
    <h2>{t['aff']}</h2>
    <div class="cols" style="margin-top:28px">
      <div>
        <h3>{t['member']}</h3>
        <ul class="aff">
{nl.join(aff_li(lang, a) for a in R.MEMBER)}
        </ul>
      </div>
      <div>
        <h3>{t['former']}</h3>
        <ul class="aff">
{nl.join(aff_li(lang, a) for a in R.FORMER)}
        </ul>
      </div>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <span>© Ricardo Mendes Ribeiro 2022–2026 · <a href="{t['home']}">{t['back']}</a></span>
    <a href="#top">{t['top']}</a>
  </div>
</footer>
</body>
</html>
"""


write("index.html", (src / "template.html").read_text(encoding="utf-8"))
write("en/index.html", (src / "template.en.html").read_text(encoding="utf-8"))
write("investigacao/index.html", research_page("pt"))
write("en/research/index.html", research_page("en"))
