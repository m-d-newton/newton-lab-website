#!/usr/bin/env python3
"""Generates the Newton Lab static site into ./site"""
import json, html, os, datetime
from themes import THEMES, COLLAB
from news import NEWS
import profile as PR

SITE = "https://www.newton-lab.uk"
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))  # the repository root is the website
TODAY = datetime.date.today().isoformat()
EMAIL = "matthew.newton@sheffield.ac.uk"
SCHOLAR = "https://scholar.google.com/citations?hl=en&user=Hpw7nPQAAAAJ&view_op=list_works"
ORCID = "https://orcid.org/0000-0002-9453-6791"
CRICK_PROFILE = "https://www.crick.ac.uk/research/find-a-researcher/matt-newton"
UNI_PROFILE = "https://sheffield.ac.uk/biosciences/people/academic-staff/matt-newton"
SMASH = "https://smash.sites.sheffield.ac.uk/"
INA = "https://sheffield.ac.uk/nucleic-acids"
e = html.escape

NAV = [("/", "Home"), ("/research/", "Research"), ("/publications/", "Publications"),
       ("/team/", "Team"), ("/news/", "News"), ("/opportunities/", "Opportunities")]

# Each paper: title, journal, year, url, slug (for /images/publications/<slug>.jpg and /papers/<slug>.pdf), authors, summary
PUBS = [
    dict(t="TRF2 mediates force-resistant bridging of distal telomeric DNA repeats", j="Nature Communications", y=2026,
         u="https://www.nature.com/articles/s41467-026-81119-x", slug="trf2-bridging-2026",
         a="Newton MD*†, Catley TE*, Whittle S, Galanti L, Wiggins L, Holmes EP, Daccache D, Anand R, Allwood EG, Greensill M, Segura-Bayona S, Belan O, Gamill MC, Maslen S, Skehel M, Pyne ALB†, Boulton SJ†",
         note="*Co-first author. †Co-corresponding author.",
         d="In this work we developed new methods to watch the shelterin complex acting on telomeric repeat DNA in real time, at single-molecule resolution. Using them, we discovered a previously unknown activity of TRF2: it bridges distant telomeric DNA repeats. We propose that this bridging is a critical step in forming T-loops, which has important consequences for understanding how TRF2 protects the ends of our chromosomes."),
    dict(t="Negative DNA supercoiling induces genome-wide Cas9 off-target activity", j="Molecular Cell", y=2023,
         u="https://www.cell.com/molecular-cell/fulltext/S1097-2765(23)00701-3", slug="cas9-supercoiling-2023",
         a="Newton MD, Losito M, Smith QM, Parnandi N, Taylor BJM, Akcakaya P, Maresca M, Wang Y, Boulton SJ, King GA, Cuomo E, Rueda DS",
         d="Here we used optical tweezers to negatively supercoil DNA and showed that supercoiling induces CRISPR/Cas9 off-target activity. We then developed a next-generation sequencing approach to detect supercoiling-dependent off-targets across the genome, revealing tens of thousands of previously unknown off-target sites. These findings have significant implications for developing safe and effective gene-editing therapies."),
    dict(t="HLTF resolves G4s and promotes G4-induced replication fork slowing to maintain genome stability", j="Molecular Cell", y=2024,
         u="https://doi.org/10.1016/j.molcel.2024.07.018", slug="hltf-2024",
         a="Bai G, Endres T, Kühbacher U, Mengoli V, Greer BH, Peacock EM, Newton MD, Stanage T, Dello Stritto MR, Lungu R, Crossley MP, Sathirachinda A, Cortez D, Boulton SJ, Cejka P, Eichman BF, Cimprich KA",
         d="In this work we developed an assay to measure how helicases unwind G-quadruplex (G4) structures in DNA. This showed that HLTF specifically unwinds G4s in double-stranded DNA, unlike PIF1, which can unwind G4s in both single- and double-stranded DNA."),
    dict(t="HELQ is a dual-function DSB repair enzyme modulated by RPA and RAD51", j="Nature", y=2022,
         u="https://www.nature.com/articles/s41586-021-04261-0", slug="helq-2022",
         a="Anand R, Buechelmaier E, Belan O, Newton MD, Vancevska A, Kaczmarczyk A, Takaki T, Rueda DS, Powell SN, Boulton SJ",
         d="Here we developed a TIRF single-molecule FRET assay to measure removal of the single-stranded DNA-binding protein RPA by the HELQ helicase. This showed that HELQ can directly remove RPA from single-stranded DNA, an activity we showed is important for HELQ's strand-annealing role in microhomology-mediated double-strand break repair in cells."),
    dict(t="Search and processing of Holliday junctions within long DNA by junction-resolving enzymes", j="Nature Communications", y=2022,
         u="https://www.nature.com/articles/s41467-022-33503-6", slug="holliday-junctions-2022",
         a="Kaczmarczyk A, Déclais AC, Newton MD, Boulton S, Lilley D, Rueda DS",
         d="In this work we observed, for the first time at single-molecule resolution, the full reaction pathway of the Holliday junction-resolving enzymes endonuclease I and GEN1. Both enzymes search DNA for junctions by one-dimensional diffusion and, once bound, cleave the junction within seconds and release the cut product. By mechanically manipulating the DNA, we showed that recognition and cleavage depend on the specific structure of the junction, revealing important mechanistic details of homologous recombination."),
    dict(t="CRISPR/Cas9 on- and off-target activity using correlative force and fluorescence single-molecule microscopy", j="Methods in Molecular Biology 2478", y=2022,
         u="https://doi.org/10.1007/978-1-0716-2229-2_13", slug="cas9-methods-2022",
         a="Newton MD, Taylor BJ, Cuomo ME, Rueda DS",
         d="Here we describe step by step how to use optical tweezers combined with confocal fluorescence microscopy and microfluidics to watch single Cas9 complexes binding and cutting DNA. The chapter covers preparing labelled guides and DNA, imaging on-target and force-induced off-target binding, mapping where off-target events occur, measuring how long they last, and measuring the force needed to break apart Cas9 after it has cut."),
    dict(t="A minimal load-and-lock Ru(II) luminescent DNA probe", j="Angewandte Chemie", y=2021,
         u="https://onlinelibrary.wiley.com/doi/full/10.1002/ange.202108077", slug="ru-probe-2021",
         a="Newton MD*, Fairbanks SD*, Thomas JA, Rueda D", note="*Co-first author.",
         d="Here we combined optical-tweezers force spectroscopy with confocal microscopy to determine how a ruthenium-based luminescent probe binds DNA. This revealed a DNA-threading mechanism that is highly sensitive to DNA tension, with implications for developing new DNA probes and DNA-targeting drugs."),
    dict(t="Cas12a target search and cleavage on force-stretched DNA", j="Physical Chemistry Chemical Physics", y=2021,
         u="https://pubs.rsc.org/en/content/articlehtml/2021/cp/d1cp03408a", slug="cas12a-2021"),
    dict(t="Generation of versatile ss-dsDNA hybrid substrates for single-molecule analysis", j="STAR Protocols 2(2)", y=2021,
         u="https://doi.org/10.1016/j.xpro.2021.100588", slug="star-protocols-2021",
         a="Belan O, Moore G, Kaczmarczyk A, Newton MD, Anand R, Boulton SJ, Rueda DS",
         d="Here we describe a fast, flexible way to make DNA molecules with single-stranded gaps of chosen length and position for single-molecule experiments. Cas9 nickase cuts one strand at two chosen sites, and stretching the DNA in optical tweezers melts out the segment between them. We show gaps from 0.2 to 18 kilobases and use them to watch RAD-51 filaments growing in both directions."),
    dict(t="A conserved ATP- and Scc2/4-dependent activity for cohesin in tethering DNA molecules", j="Science Advances", y=2019,
         u="https://www.science.org/doi/full/10.1126/sciadv.aay6804", slug="cohesin-2019",
         a="Gutierrez-Escribano P*, Newton MD*, Llauró A, Huber J, Tanasie L, Davy J, Aly I, Aramayo R, Montoya A, Kramer H, Stigler J, Rueda D, Aragon L",
         note="*Co-first author.",
         d="In this work we investigated how cohesin holds sister chromatids together, a process vital for chromosome segregation and cell division. Using optical tweezers, we showed that cohesin complexes tether DNA molecules in the presence of ATP and the cohesin loader complex Scc2/4, an activity conserved from yeast to humans. This established a powerful assay for studying cohesin and gave new insight into its mechanism of sister-chromatid cohesion."),
    dict(t="DNA stretching induces Cas9 off-target activity", j="Nature Structural & Molecular Biology", y=2019,
         u="https://www.nature.com/articles/s41594-019-0188-z", slug="cas9-stretching-2019",
         a="Newton MD, Taylor BJM, Driessen R, Roos L, Cvetesic N, Allyjaun S, Lenhard B, Cuomo E, Rueda DS",
         d="Here we discovered a previously unknown potential for the CRISPR/Cas9 gene-editing complex to act at off-target sites. We established an optical-tweezers assay to watch Cas9 at work on a single molecule of DNA, and used it to show that Cas9 becomes less specific when the DNA is stretched. This changed how Cas9 activity is understood: its specificity is determined by both sequence recognition and the structure of the target DNA."),
]

PREPRINTS = [
    dict(t="Oncogenic ESR1 fusions form chromatin-anchored condensates that remodel nuclear architecture", j="bioRxiv", y=2026,
         u="https://doi.org/10.64898/2026.10.01.755872", slug="esr1-condensates-preprint-2026",
         a="Gherghelas AM, Fili N, Boulger A, Twelvetrees A, Wang L, Frame L, Howard JAL, Newton MD, Leake MC, Toseland CP",
         d="Here we used optical tweezers to probe phase-separated nuclear condensates directly and watch how they respond to mechanical force. This showed that condensates formed by oncogenic ESR1 fusions are anchored to chromatin, with important consequences for how they reprogram transcription."),
    dict(t="Binding kinetics oppositely regulates type II topoisomerase relaxation and decatenation activities", j="bioRxiv", y=2025,
         u="https://doi.org/10.64898/2025.12.09.693212", slug="topoisomerase-preprint-2025",
         a="Battaglia C, Conforto F, Fosado YAG, Newton MD, Cutts E, Michieletto D, Valdés A",
         d="In this work we developed single-molecule optical-tweezers assays to detect and track type II topoisomerases diffusing on DNA. This revealed that salt-dependent binding and diffusion kinetics determine whether the enzyme relaxes or decatenates DNA."),
]

TEAM = [
    ("Dr Matt Newton", "Group leader", EMAIL, "matt-newton"),
    ("Dr Ellen Allwood", "Postdoctoral researcher (2025–)", "e.allwood@sheffield.ac.uk", "ellen-allwood"),
    ("Mark Greensill", "PhD student", "MAGreensill1@sheffield.ac.uk", "mark-greensill"),
    ("Sylvia Whittle", "PhD student", "sylvia.whittle@sheffield.ac.uk", "sylvia-whittle"),
    ("Marina Maican", "PhD student", "mmaican1@sheffield.ac.uk", "marina-maican"),
    ("Imogen Tose", "MRC DiMeN iCASE PhD student", "itose1@sheffield.ac.uk", "imogen-tose"),
    ("Jamie Gibbin", "PhD student", "jigibbin1@sheffield.ac.uk", "jamie-gibbin"),
    ("Soong S Hee", "MSc student", "sshee1@sheffield.ac.uk", "soong-s-hee"),
    ("Henry Medhurst", "MSc student", "hmedhurst1@sheffield.ac.uk", "henry-medhurst"),
]
ALUMNI = [
    ("Rose Thomas", "MSc student", "rose-thomas"),
    ("Ben Stewart-Miles", "MSc student", "ben-stewart-miles"),
    ("James Large", "MSc student (2024–25) and research technician (2025). Now a PhD student at the Francis Crick Institute.", "james-large"),
    ("Dr Libby Holmes", "PhD student (2020–25)", "libby-holmes"),
    ("Frances Booth", "SURE summer student (2025)", "frances-booth"),
]

POSITIONS = [
    ("Oestrogen receptor and genome-wide transcription during development",
     "Fully funded PhD studentship, BBSRC Yorkshire Bioscience DLA programme"),
    ("Apicoplast genome organisation in Plasmodium falciparum",
     "Fully funded iCASE PhD studentship, BBSRC Yorkshire Bioscience DTP"),
    ("Nuclear myosin VI, DNA repair and therapeutic potential",
     "Fully funded PhD studentship, BBSRC Yorkshire Bioscience DTP"),
]
FINDAPHD = "https://www.findaphd.com/phds/?Keywords=Newton+Sheffield+single-molecule"

ORG = {
    "@type": "ResearchOrganization", "@id": SITE + "/#lab", "name": "Newton Lab",
    "alternateName": "Newton Lab, University of Sheffield",
    "url": SITE + "/", "email": EMAIL, "logo": SITE + "/assets/icon-512.png",
    "description": "Single-molecule biophysics group at the University of Sheffield studying DNA–protein interactions with optical tweezers and fluorescence microscopy.",
    "parentOrganization": {"@type": "CollegeOrUniversity", "name": "University of Sheffield", "url": "https://www.sheffield.ac.uk/",
                           "department": {"@type": "Organization", "name": "School of Biosciences"}},
    "address": {"@type": "PostalAddress", "streetAddress": "Firth Court, Western Bank", "addressLocality": "Sheffield",
                "postalCode": "S10 2TN", "addressCountry": "GB"},
    "knowsAbout": ["single-molecule biophysics", "optical tweezers", "correlative force and fluorescence microscopy", "atomic force microscopy", "DNA–protein interactions", "telomeres", "shelterin", "T-loops", "CRISPR/Cas9", "Cas9 off-target activity", "gene editing", "DNA damage", "DNA repair", "Holliday junctions", "DNA supercoiling", "DNA-binding drugs", "triplex-forming oligonucleotides", "genome organisation", "cohesin", "topoisomerases"],
    "founder": {"@id": SITE + "/#matt-newton"},
    "memberOf": [{"@type": "Organization", "name": "Institute for Nucleic Acids, University of Sheffield", "url": INA},
                 {"@type": "Organization", "name": "Centre for Single Molecule Biology, University of Sheffield", "url": SMASH}],
}
PI = {
    "@type": "Person", "@id": SITE + "/#matt-newton", "name": "Matt Newton", "honorificPrefix": "Dr",
    "givenName": "Matthew", "familyName": "Newton",
    "alternateName": ["Matthew Newton", "Matthew D. Newton", "Matthew David Newton", "Newton MD"],
    "jobTitle": "Independent Research Fellow (Wellcome Early Career Award)", "email": EMAIL,
    "url": SITE + "/matt-newton/", "image": SITE + "/images/team/matt-newton.jpg",
    "description": PR.BIO_SHORT,
    "worksFor": {"@id": SITE + "/#lab"},
    "affiliation": {"@type": "CollegeOrUniversity", "name": "University of Sheffield", "url": "https://www.sheffield.ac.uk/"},
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Imperial College London"},
                 {"@type": "CollegeOrUniversity", "name": "University of Edinburgh"},
                 {"@type": "ResearchOrganization", "name": "The Francis Crick Institute"}],
    "memberOf": [{"@type": "Organization", "name": "British Biophysical Society"},
                 {"@type": "Organization", "name": "Institute for Nucleic Acids, University of Sheffield", "url": INA}],
    "award": ["Wellcome Early Career Award (2022)", "Best Poster Prize, 15th Nucleic Acids Forum (2019)"],
    "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0002-9453-6791"},
    "sameAs": [ORCID, UNI_PROFILE, "https://scholar.google.com/citations?user=Hpw7nPQAAAAJ", CRICK_PROFILE, "https://www.wikidata.org/wiki/Q59195826"],
    "knowsAbout": ORG["knowsAbout"],
}

ICON = '''<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><circle cx="6" cy="15" r="5" fill="none" stroke="#172238" stroke-width="1.6"/><circle cx="24" cy="15" r="5" fill="none" stroke="#172238" stroke-width="1.6"/><line x1="11" y1="15" x2="19" y2="15" stroke="#172238" stroke-width="1.6"/><circle cx="15" cy="15" r="2.2" fill="#0B6E4F"/></svg>'''


def page(path, title, description, body, ld, extra_head="", scripts=""):
    url = SITE + path
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if (h == path or (h != "/" and path.startswith(h))) else ""}>{label}</a></li>' for h, label in NAV)
    graph = {"@context": "https://schema.org", "@graph": ld}
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta name="author" content="Dr Matt Newton">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Newton Lab, University of Sheffield">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/icon-512.png">
<link rel="preload" href="/assets/fonts/source-serif-4-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/schibsted-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<meta name="theme-color" content="#F9FAFB">
{extra_head}<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="wordmark" href="/">{ICON}<span>Newton Lab<small>University of Sheffield</small></span></a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer class="site-footer"><div class="wrap">
<address><strong>Newton Lab</strong><br>School of Biosciences, University of Sheffield<br>Firth Court, Western Bank<br>Sheffield S10 2TN<br><a href="mailto:{EMAIL}">{EMAIL}</a></address>
<ul>
<li><a href="/matt-newton/">About Dr Matt Newton</a></li>
<li><a href="{SCHOLAR}">Google Scholar</a></li>
<li><a href="{ORCID}">ORCID</a></li>
<li><a href="{UNI_PROFILE}">University staff profile</a></li>
<li><a href="{INA}">Institute for Nucleic Acids</a></li>
<li><a href="{SMASH}">Single Molecules @ Sheffield</a></li>
</ul>
</div></footer>
{scripts}</body>
</html>
'''
    out = os.path.join(OUT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(doc)


def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}


def pub_li(p):
    """Compact entry used on the homepage."""
    title = f'<a class="pub-title" href="{e(p["u"])}">{e(p["t"])}</a>' if p["u"] else f'<span class="pub-title">{e(p["t"])}</span>'
    return f'<li>{title}<span class="pub-meta"><i>{e(p["j"])}</i>, {p["y"]}</span></li>'


def pub_full(p):
    """Full entry on the publications page: figure, title, authors, summary, links."""
    title = f'<a href="{e(p["u"])}">{e(p["t"])}</a>' if p["u"] else e(p["t"])
    authors = ""
    if p.get("a"):
        authors = e(p["a"]).replace("Newton MD", "<b>Newton MD</b>")
        authors = f'<p class="pub-authors">{authors}</p>'
        if p.get("note"): authors += f'<p class="pub-note">{e(p["note"])}</p>'
    summary = f'<p class="pub-summary">{e(p["d"])}</p>' if p.get("d") else ""
    links = []
    if p["u"]: links.append(f'<a href="{e(p["u"])}">{"Read the preprint" if p["j"] == "bioRxiv" else "Read the paper"}</a>')
    pdf = os.path.join(OUT, "papers", f'{p["slug"]}.pdf')
    if os.path.exists(pdf):
        mb = max(1, round(os.path.getsize(pdf) / 1e6))
        links.append(f'<a href="/papers/{p["slug"]}.pdf" download>PDF, {mb} MB</a>')
    links_html = f'<p class="pub-links">{" ".join(links)}</p>' if links else ""
    return f'''<li class="pub" id="{p["slug"]}">
<div class="pub-fig"><span aria-hidden="true">{e(p["j"].split(" 2")[0])}</span><img src="/images/publications/{p["slug"]}.jpg" alt="Figure from {e(p["t"])}" width="960" height="720" loading="lazy" onerror="this.remove()"></div>
<div class="pub-body">
<h3 class="pub-head">{title}</h3>
<p class="pub-meta"><i>{e(p["j"])}</i>, {p["y"]}</p>
{authors}{summary}{links_html}
</div>
</li>'''


def article_ld(p):
    d = {"@type": "ScholarlyArticle", "headline": p["t"], "datePublished": str(p["y"]),
         "isPartOf": {"@type": "Periodical", "name": p["j"]}, "author": {"@id": SITE + "/#matt-newton"}}
    if p["u"]: d["url"] = p["u"]
    if p.get("d"): d["abstract"] = p["d"]
    return d

def news_li(n, full=True):
    title = f'<a href="{e(n["link"])}">{e(n["title"])}</a>' if n.get("link") else e(n["title"])
    if not full:
        return f'''<li class="news-item"><p class="news-meta">{e(n["kind"])}, {e(n["date"])}</p><h3>{title}</h3></li>'''
    return f'''<li class="news-item news-full" id="{n["slug"]}">
<div class="news-fig" aria-hidden="true"><span>{e(n["kind"])}</span><img src="/images/news/{n["slug"]}.jpg" alt="" loading="lazy" onerror="this.remove()"></div>
<div><p class="news-meta">{e(n["kind"])}, {e(n["date"])}</p><h3>{title}</h3><p>{e(n["text"])}</p></div>
</li>'''

# ---------------- Home
home = f'''
<section class="hero">
<h1>Single-molecule biophysics of DNA–protein interactions</h1>
<p class="lede">We hold single DNA molecules in optical tweezers and watch individual proteins find, bind and process them in real time, to understand the mechanisms behind human health and disease. The lab is led by <a href="/matt-newton/">Dr Matt Newton</a> at the University of Sheffield.</p>
<figure class="figure">
<img class="cover" src="/images/molecular-cell-cover-1200.jpg" srcset="/images/molecular-cell-cover-1200.jpg 1200w, /images/molecular-cell-cover-2000.jpg 2000w" sizes="(max-width: 68rem) 100vw, 65rem" width="2000" height="1039" alt="Illustration of two gloved hands stretching a DNA double helix apart, its base pairs breaking in the middle, against a dark background of radiating streaks." fetchpriority="high">
<figcaption>Our cover art for <i>Molecular Cell</i>. Artwork by <a href="https://www.instagram.com/dottedleafs/">@dottedleafs</a>.</figcaption>
</figure>
</section>

<section class="two-col">
<h2>Our research</h2>
<div>
<ul class="themes">{"".join(f'<li><h3><a href="/research/{t["slug"]}/">{e(t["h1"])}</a></h3><p>{e(t["card"])}</p></li>' for t in THEMES)}</ul>
<a class="button" href="/research/">Read about our research</a>
</div>
</section>

<section class="two-col">
<h2>Latest news</h2>
<div>
<ul class="news">{"".join(news_li(n, full=False) for n in NEWS[:3])}</ul>
<p style="margin-top:1rem"><a href="/news/">All news</a></p>
</div>
</section>

<section class="two-col">
<h2>Recent papers</h2>
<div>
<ul class="pubs">{"".join(pub_li(p) for p in sorted([x for x in PUBS if x["u"]], key=lambda x: -x["y"])[:3])}</ul>
<p style="margin-top:1rem"><a href="/publications/">All publications</a></p>
</div>
</section>

<section class="two-col">
<h2>Join us</h2>
<div>
<p>We welcome enquiries from prospective PhD students, postdocs and fellowship applicants interested in single-molecule biophysics in Sheffield. See <a href="/opportunities/">current opportunities</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
</section>
'''
page("/", "Newton Lab | Single-molecule biophysics, University of Sheffield",
     "The Newton Lab at the University of Sheffield uses optical tweezers and single-molecule fluorescence to study telomeres, CRISPR/Cas9, DNA repair and genome biology.",
     home, [ORG, PI, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Newton Lab", "publisher": {"@id": SITE + "/#lab"}, "inLanguage": "en-GB"}],
     extra_head='<link rel="preload" as="image" href="/images/molecular-cell-cover-1200.jpg" imagesrcset="/images/molecular-cell-cover-1200.jpg 1200w, /images/molecular-cell-cover-2000.jpg 2000w" imagesizes="(max-width: 68rem) 100vw, 65rem">\n')

# ---------------- Research hub and theme pages
ALLP = {p["slug"]: p for p in PREPRINTS + PUBS}

def collab_li(k):
    n, inst, what, url = COLLAB[k]
    ini = "".join(w[0] for w in n.replace("Prof ", "").replace("Dr ", "").split()[::max(1, len(n.replace("Prof ", "").replace("Dr ", "").split()) - 1)])[:2].upper()
    ini = {"vanhouten": "BV"}.get(k, ini)
    return f'''<li class="collab"><div class="avatar collab-avatar" aria-hidden="true">{ini}<img src="/images/collaborators/{k}.jpg" alt="" width="112" height="112" loading="lazy" onerror="this.remove()"></div><div><a class="collab-name" href="{e(url)}">{e(n)}</a>, {e(inst)}<span>{e(what)}</span></div></li>'''

def related_li(slug):
    p = ALLP[slug]
    return f'<li><a class="pub-title" href="/publications/#{slug}">{e(p["t"])}</a><span class="pub-meta"><i>{e(p["j"])}</i>, {p["y"]}</span></li>'

theme_cards = "".join(f'''<li><h3><a href="/research/{t["slug"]}/">{e(t["h1"])}</a></h3><p>{e(t["card"])}</p></li>''' for t in THEMES)
all_collab = "".join(collab_li(k) for k in COLLAB)

research = f'''
<h1>Single-molecule biophysics research</h1>
<p class="lede">We study how proteins and drugs interact with DNA, one molecule at a time. Using optical tweezers, fluorescence and atomic force microscopy at the University of Sheffield, we watch the molecular machinery that protects, repairs and edits our genome.</p>

<section class="two-col">
<h2>Research areas</h2>
<div><ul class="themes">{theme_cards}</ul></div>
</section>


<section class="two-col" id="collaborators">
<h2>Collaborators</h2>
<div>
<p>Our work is highly collaborative. We work closely with:</p>
<ul class="collabs">{all_collab}</ul>
<p>We are part of the <a href="{INA}">Institute for Nucleic Acids</a> and the <a href="{SMASH}">Centre for Single Molecule Biology</a> at the University of Sheffield. If you have a DNA- or RNA-binding protein, nucleic acid structure or DNA-targeting compound you would like to see one molecule at a time, <a href="mailto:{EMAIL}">get in touch</a>.</p>
</div>
</section>
'''
page("/research/", "Single-molecule biophysics research | Newton Lab, Sheffield",
     "Single-molecule biophysics at the University of Sheffield: optical tweezers studies of telomeres, CRISPR/Cas9, DNA repair, genome organisation and DNA-binding drugs.",
     research, [{"@id": SITE + "/#lab", **{k: ORG[k] for k in ("@type", "name", "url")}},
                {"@type": "CollectionPage", "name": "Research", "url": SITE + "/research/", "about": ORG["knowsAbout"], "isPartOf": {"@id": SITE + "/#website"},
                 "hasPart": [{"@type": "WebPage", "name": t["h1"], "url": f"{SITE}/research/{t['slug']}/"} for t in THEMES]},
                crumbs("Research", "/research/")])

for t in THEMES:
    path = f"/research/{t['slug']}/"
    secs = "".join(f'''<section class="two-col"><h2>{e(h)}</h2><div>{"".join(f"<p>{e(x)}</p>" for x in paras)}</div></section>''' for h, paras in t["sections"])
    fig = ""
    if t["figure"]:
        src, alt, cap = t["figure"]
        fig = f'''<figure class="res-fig"><img src="{src}" alt="{e(alt)}" width="1200" height="600" loading="lazy" onerror="this.parentNode.hidden=true"><figcaption>{e(cap)}</figcaption></figure>'''
    rel = "".join(related_li(sl) for sl in t["pubs"])
    col = "".join(collab_li(k) for k in t["collab"])
    others = "".join(f'<li><a href="/research/{o["slug"]}/">{e(o["nav"])}</a></li>' for o in THEMES if o is not t)
    body = f'''
<p class="crumb"><a href="/research/">Research</a></p>
<h1>{e(t["h1"])}</h1>
<p class="lede">{e(t["lede"])}</p>
{fig}
{secs}
<section class="two-col"><h2>Key papers</h2><div><ul class="pubs">{rel}</ul><p style="margin-top:1rem"><a href="/publications/">All publications</a></p></div></section>
<section class="two-col"><h2>Collaborators</h2><div><ul class="collabs">{col}</ul></div></section>
<section class="two-col"><h2>More research</h2><div><ul class="more-research">{others}</ul></div></section>
'''
    ld = [{"@id": SITE + "/#lab", **{k: ORG[k] for k in ("@type", "name", "url")}},
          {"@type": "WebPage", "name": t["h1"], "url": SITE + path, "description": t["desc"],
           "about": t["keywords"], "isPartOf": {"@id": SITE + "/#website"}, "author": {"@id": SITE + "/#lab"},
           "citation": [article_ld(ALLP[sl]) for sl in t["pubs"]]},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Research", "item": SITE + "/research/"},
              {"@type": "ListItem", "position": 3, "name": t["nav"], "item": SITE + path}]}]
    page(path, t["title"], t["desc"], body, ld,
         extra_head=f'<meta name="keywords" content="{e(", ".join(t["keywords"]))}">\n')

# ---------------- Publications
by_year = {}
for p in PUBS: by_year.setdefault(p["y"], []).append(p)
pub_html = "".join(f'<h2 class="year">{y}</h2><ul class="pub-list">{"".join(pub_full(p) for p in ps)}</ul>'
                   for y, ps in sorted(by_year.items(), reverse=True))
pubs = f'''
<h1>Publications</h1>
<p class="lede">Selected papers from the lab. For a complete, up-to-date list see <a href="{SCHOLAR}">Google Scholar</a>.</p>
<h2 class="year">Preprints</h2><ul class="pub-list">{"".join(pub_full(p) for p in PREPRINTS)}</ul>
{pub_html}
'''
page("/publications/", "Publications | Newton Lab, University of Sheffield",
     "Papers from the Newton Lab on single-molecule biophysics, including Cas9 off-target activity, DNA supercoiling, Holliday junction resolution, Cas12a and cohesin.",
     pubs, [{"@type": "CollectionPage", "name": "Publications", "url": SITE + "/publications/",
             "mainEntity": {"@type": "ItemList", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "item": article_ld(p)} for i, p in enumerate(PREPRINTS + PUBS)]}},
            PI, crumbs("Publications", "/publications/")])

# ---------------- Team
def initials(n):
    parts = [w for w in n.replace("Dr ", "").split() if w]
    return (parts[0][0] + parts[-1][0]).upper()

def card(n, r, slug, m=None):
    mail = f'<a href="mailto:{e(m)}">{e(m).replace("@", "@<wbr>")}</a>' if m else ""
    return f'''<li class="person">
<div class="avatar" aria-hidden="true">{initials(n)}<img src="/images/team/{slug}.jpg" alt="" width="144" height="144" loading="lazy" onerror="this.remove()"></div>
<div><h3>{f'<a href="/matt-newton/">{e(n)}</a>' if slug == "matt-newton" else e(n)}</h3><p>{e(r)}</p>{mail}</div>
</li>'''

team_html = "".join(card(n, r, slug, m) for n, r, m, slug in TEAM)
alumni_html = "".join(card(n, d, slug) for n, d, slug in ALUMNI)
team = f'''
<h1>Team</h1>
<p class="lede">The people behind the experiments, based in Firth Court, School of Biosciences, University of Sheffield.</p>
<ul class="team">{team_html}</ul>
<section class="two-col">
<h2>Former members</h2>
<div><ul class="team alumni-grid">{alumni_html}</ul></div>
</section>
'''
team_ld = [{"@type": "Person", "name": n.replace("Dr ", ""), **({"honorificPrefix": "Dr"} if n.startswith("Dr ") else {}),
            "jobTitle": r, "email": m, "memberOf": {"@id": SITE + "/#lab"}} for n, r, m, _ in TEAM[1:]]
page("/team/", "Team | Newton Lab, University of Sheffield",
     "Meet the Newton Lab: Dr Matt Newton and the postdocs, PhD and MSc students studying single-molecule biophysics at the University of Sheffield.",
     team, [PI] + team_ld + [crumbs("Team", "/team/")])

# ---------------- Opportunities
pos_html = "".join(f'<li><h3>{e(t)}</h3><p>{e(f)}</p></li>' for t, f in POSITIONS)
opps = f'''
<h1>Opportunities</h1>
<p class="lede">Want to do single-molecule biophysics in Sheffield? We are always happy to hear from motivated people at every career stage.</p>
<section class="two-col">
<h2>PhD studentships</h2>
<div>
<ul class="positions">{pos_html}</ul>
<p style="margin-top:1rem"><a href="{FINDAPHD}">Find and apply for these projects on FindAPhD</a></p>
</div>
</section>
<section class="two-col" id="summer-students">
<h2>Summer students</h2>
<div>
<p>We host undergraduate students for funded summer research projects, giving hands-on experience of single-molecule biophysics in a research lab. Schemes that can fund a summer project with us include:</p>
<ul class="positions">
<li><h3><a href="https://sheffield.ac.uk/sure/what-sure">Sheffield Undergraduate Research Experience (SURE)</a></h3><p>Funded summer research scholarships for current University of Sheffield undergraduates.</p></li>
<li><h3><a href="https://www.physicsoflife.org.uk/summerbursaries.html">Physics of Life Network (PoLNET) summer bursaries</a></h3><p>Bursaries for summer research projects at the interface of physics and the life sciences.</p></li>
<li><h3><a href="https://www.biochemistry.org/grants-and-awards/grants-and-bursaries/summer-vacation-studentships/">Biochemical Society summer vacation studentships</a></h3><p>Funding for undergraduate summer research projects in the molecular biosciences.</p></li>
</ul>
<p style="margin-top:1rem">Applications usually need a supervisor and a project agreed in advance, so please <a href="mailto:{EMAIL}">get in touch</a> well before the scheme deadline. Check each scheme's website for eligibility and dates.</p>
</div>
</section>

<section class="two-col">
<h2>Postdocs and fellowships</h2>
<div>
<p>We support applications for independent fellowships (for example Marie Skłodowska-Curie, BBSRC Discovery, Royal Society and Wellcome schemes) and for funded postdoctoral positions. Please email with your CV and a short summary of your interests.</p>
</div>
</section>
<section class="two-col">
<h2>Get in touch</h2>
<div>
<p>If nothing above fits, email <a href="mailto:{EMAIL}">{EMAIL}</a> to talk about future opportunities, summer projects or MSc research placements.</p>
</div>
</section>
'''
page("/opportunities/", "PhD, postdoc and summer projects | Newton Lab, Sheffield",
     "PhD studentships, summer student projects, postdoc and fellowship opportunities in single-molecule biophysics and optical tweezers at the University of Sheffield.",
     opps, [{"@id": SITE + "/#lab", **{k: ORG[k] for k in ("@type", "name", "url")}}, crumbs("Opportunities", "/opportunities/")])

# ---------------- PI profile
def rows(items):
    return "".join(f'<li><span class="cv-when">{e(w)}</span> <span>{e(x)}</span></li>' for w, x in items)
talks = "".join(f'<li><span class="cv-when">{e(y)}</span> <span>{e(ev)} <em>{e(role)}</em></span></li>' for y, ev, role in PR.TALKS)
profile_body = f'''
<div class="profile-head">
<img class="profile-photo" src="/images/team/matt-newton.jpg" alt="Dr Matt Newton" width="144" height="144">
<div>
<h1>Dr Matt Newton</h1>
<p class="lede">Single-molecule biophysicist. Wellcome Early Career Award Independent Research Fellow and group leader, School of Biosciences, University of Sheffield.</p>
<p class="profile-links"><a href="mailto:{EMAIL}">{EMAIL}</a> <a href="{ORCID}">ORCID</a> <a href="{SCHOLAR}">Google Scholar</a> <a href="{UNI_PROFILE}">University profile</a></p>
</div>
</div>

<section class="two-col"><h2>Biography</h2><div>{"".join(f"<p>{e(p)}</p>" for p in PR.BIO_LONG)}</div></section>

<section class="two-col"><h2>Expertise</h2><div><ul class="tags">{"".join(f"<li>{e(x)}</li>" for x in PR.EXPERTISE)}</ul></div></section>

<section class="two-col" id="speaking"><h2>Invite Matt to speak or review</h2><div>
<p>Matt welcomes invitations to speak at conferences, seminars, workshops and training courses on single-molecule biophysics, optical tweezers, telomere biology, CRISPR/Cas9 specificity and DNA repair, and to review manuscripts and grant applications in these areas. Please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h3>Short biography for programmes</h3>
<p class="short-bio">{e(PR.BIO_SHORT)}</p>
</div></section>

<section class="two-col"><h2>Invited and selected talks</h2><div><ul class="cv">{talks}</ul></div></section>
<section class="two-col"><h2>Meeting organisation</h2><div><ul class="cv">{rows(PR.ORGANISING)}</ul></div></section>
<section class="two-col"><h2>Grant panels and peer review</h2><div><ul class="cv">{rows(PR.REVIEW)}</ul></div></section>
<section class="two-col"><h2>Career</h2><div><ul class="cv">{rows(PR.CAREER)}</ul></div></section>
<section class="two-col"><h2>Funding</h2><div><ul class="cv">{rows(PR.FUNDING)}</ul></div></section>
<section class="two-col"><h2>Memberships</h2><div><ul class="cv">{rows(PR.MEMBERSHIPS)}</ul></div></section>
<section class="two-col"><h2>Selected publications</h2><div><ul class="pubs">{"".join(related_li(sl) for sl in ["trf2-bridging-2026", "cas9-supercoiling-2023", "holliday-junctions-2022", "helq-2022", "cas9-stretching-2019", "cohesin-2019"])}</ul><p style="margin-top:1rem"><a href="/publications/">All publications</a></p></div></section>
'''
page("/matt-newton/", "Dr Matt Newton | Single-molecule biophysicist, Sheffield",
     "Dr Matt Newton, single-molecule biophysicist at the University of Sheffield: optical tweezers, telomeres, CRISPR/Cas9 and DNA repair. Biography, talks and contact.",
     profile_body,
     [{"@type": "ProfilePage", "url": SITE + "/matt-newton/", "name": "Dr Matt Newton", "mainEntity": {"@id": SITE + "/#matt-newton"},
       "isPartOf": {"@id": SITE + "/#website"}}, PI, crumbs("Dr Matt Newton", "/matt-newton/")],
     extra_head='<meta property="og:type" content="profile">\n')

# ---------------- News
news_body = f'''
<h1>News</h1>
<p class="lede">Papers, talks, conferences, workshops and courses from the lab.</p>
<ul class="news news-page">{"".join(news_li(n) for n in NEWS)}</ul>
'''
page("/news/", "News | Newton Lab, University of Sheffield",
     "News from the Newton Lab at the University of Sheffield: new papers, conference talks, workshops and courses in single-molecule biophysics.",
     news_body, [{"@id": SITE + "/#lab", **{k: ORG[k] for k in ("@type", "name", "url")}},
                 {"@type": "CollectionPage", "name": "News", "url": SITE + "/news/", "isPartOf": {"@id": SITE + "/#website"}},
                 crumbs("News", "/news/")])

# ---------------- 404
page("/404.html", "Page not found | Newton Lab",
     "This page could not be found.",
     '<h1>Page not found</h1><p class="lede">That address doesn’t match a page on this site. It may have moved when the site was rebuilt.</p><p><a class="button" href="/">Go to the homepage</a></p>',
     [], extra_head='<meta name="robots" content="noindex">\n')

# ---------------- SEO files
urls = ["/", "/matt-newton/", "/research/"] + [f"/research/{t['slug']}/" for t in THEMES] + ["/publications/", "/team/", "/news/", "/opportunities/"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("# Search engines and AI assistants are welcome to index this site.\n"
            "User-agent: *\nAllow: /\n\n"
            "User-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\n"
            "User-agent: ClaudeBot\nAllow: /\n\nUser-agent: Claude-SearchBot\nAllow: /\n\n"
            "User-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\n"
            f"Sitemap: {SITE}/sitemap.xml\n")

# llms.txt: plain-language summary for AI assistants
L = [f"# Newton Lab, University of Sheffield", "",
     "> Single-molecule biophysics lab led by Dr Matt Newton (Wellcome Early Career Award Independent Research Fellow, School of Biosciences, University of Sheffield, UK). "
     "The lab uses correlative optical tweezers, confocal fluorescence microscopy and atomic force microscopy to study DNA–protein interactions.", "",
     "## About Dr Matt Newton", ""] + [x for p in PR.BIO_LONG for x in (p, "")] + [
     "Expertise: " + "; ".join(PR.EXPERTISE) + ".", "",
     f"Contact for speaking invitations, collaborations and peer review: {EMAIL}", "",
     "## Key pages", "",
     f"- [Dr Matt Newton: biography, talks and peer review]({SITE}/matt-newton/)",
     f"- [Research overview and collaborators]({SITE}/research/)"] + \
    [f"- [{t['h1']}]({SITE}/research/{t['slug']}/): {t['desc']}" for t in THEMES] + [
     f"- [Publications]({SITE}/publications/)", f"- [Team]({SITE}/team/)", f"- [News]({SITE}/news/)", f"- [Opportunities]({SITE}/opportunities/)", "",
     "## Selected publications", ""] + \
    [f"- {p['t']}. {p['j']} ({p['y']}). {p['u']}" for p in PUBS if p.get("u")] + ["",
     "## Profiles", "", f"- ORCID: {ORCID}", f"- Google Scholar: {SCHOLAR}", f"- University of Sheffield: {UNI_PROFILE}", ""]
with open(os.path.join(OUT, "llms.txt"), "w") as f:
    f.write("\n".join(L))
with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("www.newton-lab.uk\n")
print("built")
