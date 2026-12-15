"""Check local Markdown links and heading anchors without accessing external sites."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent


def strip_code(text):
    return re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*$", "", text)


def extract_md_links(content):
    return re.findall(r"(?<!!)\[([^\]\n]+)\]\(([^)\n]+)\)", strip_code(content))


def heading_anchors(content):
    anchors, counts = set(), {}
    for line in strip_code(content).splitlines():
        match = re.match(r"^\s*(?:[-*]\s+)?#{1,6}\s+(.+)", line)
        if match:
            title = match[1].replace("\\", "").replace("`", "").lower()
            slug = re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", title))
            count = counts.get(slug, 0)
            counts[slug] = count + 1
            anchors.add(slug + (f"-{count}" if count else ""))
    return anchors


def find_broken_links(root=ROOT):
    broken, total = [], 0
    files = [*root.glob("README*.md"), *root.glob("docs/**/*.md")]
    for source in files:
        archive = "original" in source.relative_to(root).parts
        for label, link in extract_md_links(source.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc or url.path.startswith("/"):
                continue
            path = unquote(url.path)
            if path and not path.endswith((".md", ".json", "/")):
                continue
            total += 1
            target = source.parent / path if path else source
            if target.is_dir():
                target = target / "README.md"
            if not target.is_file():
                broken.append((source.relative_to(root).as_posix(), link, "missing file"))
            elif url.fragment and target.suffix == ".md" and not archive:
                anchor = unquote(url.fragment).lower()
                if anchor not in heading_anchors(target.read_text(encoding="utf-8")):
                    broken.append((source.relative_to(root).as_posix(), link, "missing heading"))
    return total, broken


def check_document_links(root=ROOT):
    total, broken = find_broken_links(root)
    for file, link, reason in broken:
        print(f"{file}: {link}: {reason}")
    print(f"Checked {total} local links; {len(broken)} broken.")
    return not broken


if __name__ == "__main__":
    raise SystemExit(0 if check_document_links() else 1)
