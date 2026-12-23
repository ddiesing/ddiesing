"""Check Markdown links and images, following HTTP redirects."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]


def check(url):
    if not url.startswith(("https://", "http://")):
        return "OK" if (ROOT / url).is_file() else "missing"
    try:
        with urlopen(Request(url, headers={"User-Agent": "ScientificProfileLinkCheck/1.0"}),
                     timeout=15) as response:
            return f"OK {response.status}"
    except (OSError, ValueError) as error:
        return str(error)


if __name__ == "__main__":
    tokens = MarkdownIt().parse((ROOT / "README.md").read_text(encoding="utf-8"))
    links = sorted({child.attrGet("href") or child.attrGet("src")
                    for token in tokens for child in token.children or []
                    if child.type in ("link_open", "image")})
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(zip(links, pool.map(check, links)))
    for success in (True, False):
        print("Accessible" if success else "Inaccessible")
        for url, status in results:
            if status.startswith("OK") == success:
                print(status, url)
    raise SystemExit(any(not status.startswith("OK") for _, status in results))
