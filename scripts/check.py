"""Check the built homepage and all local navigation before publishing."""
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

root = Path(__file__).resolve().parents[1] / "public"
with (root.parent / "hugo.toml").open("rb") as config:
    origin = tomllib.load(config)["baseURL"].rstrip("/")
errors = []
cname = root / "CNAME"
if not cname.is_file() or cname.read_text(encoding="ascii").strip() != urlsplit(origin).hostname:
    errors.append("Check static/CNAME and baseURL in hugo.toml before publishing")


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.url = f"{origin}/{page.relative_to(root)}"
        self.translations = set()
        self.headings = 0
        self.redirect = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv") == "refresh":
            self.redirect = True
        if tag == "h1":
            self.headings += 1
        if tag == "img" and "alt" not in attrs:
            errors.append(f"{self.url}: image needs alt text")
        if tag == "link" and attrs.get("rel") == "alternate":
            self.translations.add(attrs.get("hreflang"))
        for key in ("href", "src"):
            if key not in attrs:
                continue
            link = urlsplit(urljoin(self.url, attrs[key]))
            if link.netloc != urlsplit(origin).netloc:
                continue
            dest = root / unquote(link.path).lstrip("/")
            if dest.is_dir():
                dest /= "index.html"
            if not dest.is_file():
                errors.append(f"{self.url}: broken link {attrs[key]}")


for prefix in ("", "zh"):
    for page in ("", "research", "cv"):
        if not (root / prefix / page / "index.html").is_file():
            errors.append(f"Missing page /{prefix}/{page}")

pages = list(root.rglob("*.html"))
for page in pages:
    parser = Links(page)
    parser.feed(page.read_text(encoding="utf-8"))
    if parser.redirect:
        continue
    if parser.headings != 1:
        errors.append(f"{page}: expected a single h1")
    if page.name != "404.html" and parser.translations != {"en", "zh-CN"}:
        errors.append(f"{page}: check both .en.md and .zh.md versions")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(pages)} HTML pages and their local links.")
