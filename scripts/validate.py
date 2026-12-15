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

if errors:
    raise SystemExit("\n".join(errors))

print(
    f"{len(routes)} pages + 404, {checks} internal references, and {binary_checks} binary assets validated under {BASE}."
)
