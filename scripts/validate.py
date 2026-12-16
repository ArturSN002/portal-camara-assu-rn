"""Check generated links, anchors, headings, assets, and Assú/RN legislative branding."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent / "dist"
BASE = "/portal-camara-assu-rn/"
FORBIDDEN_TEXT = (
    "Ceará-Mirim",
    "Ceara-Mirim",
    "cearamirim",
    "Campo Sereno",
    "lh3.googleusercontent.com",
    "Marina Exemplo",
    "Ana Exemplo",
    "Bruno Exemplo",
    "Carlos Exemplo",
    "Lúcia Exemplo",
    "Helena Exemplo",
    "Nome a validar",
    "Endereço e telefone oficiais a confirmar",
)


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.links = []
        self.ids = []
        self.headings = 0
        self.text = file.read_text(encoding="utf-8")
        self.feed(self.text)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        self.headings += tag == "h1"
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for name in ("href", "src", "action"):
            if name in attrs:
                self.links.append(attrs[name])


documents = {path: Page(path) for path in ROOT.rglob("*.html")}
routes = json.loads((ROOT / "rotas.json").read_text(encoding="utf-8"))
errors = []
checks = 0
binary_checks = 0

if len(documents) != len(routes) + 1:
    errors.append(
        f"Manifest ({len(routes)}) and generated HTML pages ({len(documents)}) do not match."
    )

for path, parsed in documents.items():
    rel = path.relative_to(ROOT).as_posix()
    if parsed.headings != 1:
        errors.append(f"{rel}: expected one main <h1> heading, found {parsed.headings}")
    duplicate = [name for name, count in Counter(parsed.ids).items() if count > 1]
    if duplicate:
        errors.append(f"{rel}: duplicate IDs {duplicate}")
    for forbidden in FORBIDDEN_TEXT:
        if forbidden in parsed.text:
            errors.append(f"{rel}: forbidden legacy/placeholder text {forbidden!r} found")
    for ref in parsed.links:
        if urlsplit(ref).scheme or ref.startswith("//"):
            continue
        checks += 1
        address = urlsplit(urljoin(BASE + rel, ref))
        if not address.path.startswith(BASE):
            errors.append(f"{rel}: escapes project prefix: {ref!r}")
            continue
        target = ROOT / unquote(address.path.removeprefix(BASE))
        if target.is_dir():
            target /= "index.html"
        if not target.is_file():
            errors.append(f"{rel}: missing link/asset/form target {ref!r}")
        elif (
            address.fragment
            and target in documents
            and unquote(address.fragment) not in documents[target].ids
        ):
            errors.append(f"{rel}: missing anchor {ref!r}")

for img in (ROOT / "assets" / "img").rglob("*"):
    if not img.is_file():
        continue
    binary_checks += 1
    raw = img.read_bytes()
    if len(raw) < 1024:
        errors.append(f"{img.name}: image file too small ({len(raw)} bytes)")
    elif img.suffix.lower() in (".jpg", ".jpeg"):
        if not (raw[:2] == b"\xff\xd8" and b"\xff\xd9" in raw[-64:]):
            errors.append(f"{img.name}: invalid JPEG SOI/EOI markers")
    elif img.suffix.lower() == ".png":
        if not raw[:8] == b"\x89PNG\r\n\x1a\n":
            errors.append(f"{img.name}: invalid PNG signature")

for doc in (ROOT / "assets" / "docs").rglob("*.pdf"):
    binary_checks += 1
    if not doc.read_bytes().startswith(b"%PDF-"):
        errors.append(f"{doc.name}: invalid PDF header")

home_html = (ROOT / "index.html").read_text(encoding="utf-8")
if "'display-lg': ['2.5rem'" not in home_html:
    errors.append("index.html: typography scale must use rem units for A+/A++ scaling (V03)")
if 'data-header-brand class="flex items-center gap-3 shrink-0' in home_html:
    errors.append("index.html: brand link must allow shrinking on mobile viewports (V01)")
if 'placeholder="Projeto de lei, assunto ou nome"' in home_html:
    errors.append("index.html: home search placeholder too long for 320 px (V08)")

acc_html = (ROOT / "acessibilidade" / "index.html").read_text(encoding="utf-8")
if "data-inline-status" not in acc_html:
    errors.append("acessibilidade/index.html: missing inline accessibility status region (V07)")

agenda_html = (ROOT / "agenda" / "index.html").read_text(encoding="utf-8")
for marker in ('id="agenda-layout"', 'id="agenda-eventos-col"', 'id="agenda-cal-grid"', 'data-year="2026"'):
    if marker not in agenda_html:
        errors.append(f"agenda/index.html: missing regression marker {marker} (V04-V06)")

expected_panel_routes = [
    "painel/acesso", "painel", "painel/agenda", "painel/agenda/nova-sessao",
    "painel/agenda/pauta-12-2026", "painel/agenda/gerenciar-12-2026",
    "painel/agenda/outro-evento", "painel/agenda/remarcar-audiencia",
    "painel/materias", "painel/materias/nova", "painel/materias/pl-012-2026",
    "painel/noticias", "painel/revisao", "painel/revisao/sessao-mobile",
    "painel/revisao/publicar-pl-012", "painel/revisao/falha-pl-012",
    "painel/revisao/sucesso-pl-012", "painel/editais", "painel/arquivos",
    "painel/a-camara", "painel/servicos", "painel/equipe", "painel/historico",
]
for proute in expected_panel_routes:
    pfile = ROOT / proute / "index.html"
    if not pfile.is_file():
        errors.append(f"missing panel page {proute}/index.html")
    elif 'name="robots" content="noindex,nofollow"' not in pfile.read_text(encoding="utf-8"):
        errors.append(f"{proute}/index.html: expected noindex meta tag")

search_idx = (ROOT / "assets" / "search-index.js").read_text(encoding="utf-8")
if '"painel' in search_idx:
    errors.append("assets/search-index.js: must not expose admin panel routes in public search index")

nova_sessao_html = (ROOT / "painel" / "agenda" / "nova-sessao" / "index.html").read_text(encoding="utf-8")
if 'id="erro-nova-sessao"' not in nova_sessao_html or "formNovaSessao.addEventListener('submit'" not in nova_sessao_html:
    errors.append("painel/agenda/nova-sessao/index.html: missing unified submit validation (P01)")
if 'navMap = {\'Continuar para pauta\'' in nova_sessao_html or 'navMap = {"Continuar para pauta"' in nova_sessao_html:
    errors.append("painel/agenda/nova-sessao/index.html: duplicate click navigation competes with submit (P01)")

painel_ag_html = (ROOT / "painel" / "agenda" / "index.html").read_text(encoding="utf-8")
if 'flex-wrap items-center gap-3 shrink-0' in painel_ag_html:
    errors.append("painel/agenda/index.html: header action group must not combine flex-wrap and shrink-0 (P05)")
if 'flex-col xl:flex-row xl:items-center' not in painel_ag_html:
    errors.append("painel/agenda/index.html: filter bar must stack on narrow viewports (P02)")

sucesso_html = (ROOT / "painel" / "revisao" / "sucesso-pl-012" / "index.html").read_text(encoding="utf-8")
if 'flex-wrap items-center gap-2 shrink-0' in sucesso_html:
    errors.append("painel/revisao/sucesso-pl-012/index.html: badge group must allow shrinking on 320 px (P03)")

arquivos_html = (ROOT / "painel" / "arquivos" / "index.html").read_text(encoding="utf-8")
if 'flex-wrap items-center gap-2.5 shrink-0' in arquivos_html:
    errors.append("painel/arquivos/index.html: error alert actions must stack/wrap on 320 px (P04)")

if errors:
    raise SystemExit("\n".join(errors))

print(
    f"{len(routes)} pages + 404, {checks} internal references, and {binary_checks} binary assets validated under {BASE}."
)
