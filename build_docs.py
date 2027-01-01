from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
cms_base = "https://app.pagescms.org/github/CRSDesignFS/FS_moddingKnowledgeBase/main/file/"


def read_navigation(entries, pages, folders=()):
    """Mirror the CMS groups and restrict staging to their matching article paths."""
    nav = []
    for entry in entries:
        label, slug = entry["label"], entry["name"]
        if entry["type"] == "group":
            folder = re.sub("[^a-z0-9]+", "-", label.lower())
            if not folder:
                raise ValueError(label)
            child = read_navigation(entry["items"], pages, folders + (folder,))
        else:
            child = entry["path"]
            expected = "index.md"
            if folders:
                stem = re.sub("[^a-z0-9]+", "-", label.lower())
                expected = "/".join(("docs", *folders, stem)) + ".md"
            if (entry["type"] != "file" or child != expected or child in pages
                    or slug in pages.values() or not re.fullmatch("[a-z0-9-]+", slug)):
                raise ValueError(f"Invalid or duplicate CMS mapping: {slug} -> {child}")
            pages[child] = slug
        nav.append({label: child})
    return nav


pages = {}
cms = json.loads((root / ".pages.yml").read_text(encoding="utf8"))
navigation = read_navigation(cms["content"], pages)


def guide_directory(entries, depth=0):
    """List only reviewed CMS pages, in the same order as the sidebar."""
    lines = []
    for item in entries:
        (label, child), = item.items()
        if child == "index.md":
            continue
        if isinstance(child, list):
            if depth < 2:
                lines.extend(["", "#" * (depth + 2) + " " + label, ""])
            else:
                lines.append("    " * (depth - 2) + f"- **{label}**")
            lines.extend(guide_directory(child, depth + 1))
        else:
            lines.append("    " * max(0, depth - 2) + f"- [{label}]({child})")
    return lines


def homepage(body, entries):
    # Keep the CMS-editable introduction and contributor credits separate.
    credits = re.search(r"^## (?:\*\*)?Contributors(?:\*\*)?\s*$", body, re.M)
    split = credits.start() if credits else len(body)
    directory = "\n".join(guide_directory(entries)).strip()
    return "\n\n".join(part for part in (body[:split].rstrip(), directory, body[split:]) if part)


def stage_pages(content):
    for name, slug in pages.items():
        source = root / name
        if source.resolve() != source:
            raise ValueError(name)
        target = content / name
        target.parent.mkdir(parents=True, exist_ok=True)
        # Keep the editor button out of the source Markdown and the CMS editor.
        body = source.read_text(encoding="utf-8-sig").rstrip()
        if name == "index.md":
            body = homepage(body, navigation)
        button = f'<a class="md-button" href="{cms_base}{slug}">Edit in Pages CMS</a>'
        target.write_text(f"{body}\n\n---\n\n{button}\n", encoding="utf8")


def check_page(site, name):
    old = site / Path(name).with_suffix(".html")
    output = old if old.name == "index.html" else old.with_suffix("") / "index.html"

    html = output.read_text(encoding="utf8")
    if "/edit/main/" + name not in html:
        raise RuntimeError(f"Missing GitHub edit link for {name}")
    if f'href="{cms_base}{pages[name]}"' not in html:
        raise RuntimeError(f"Missing Pages CMS edit link for {name}")
    if name == "index.md":
        # Sidebar links cannot satisfy this check. Inspect the article alone.
        article = html.split("<article", 1)[-1].split("</article>", 1)[0]
        for guide in pages:
            if guide != name and f'href="{guide[:-3]}/"' not in article:
                raise RuntimeError(f"Missing homepage guide link for {guide}")
        # GitHub Pages serves this file at both / and /index.html.
        # Only redirect the directory request, preserving search and anchor links.
        redirect = (
            '<script>if (location.pathname.endsWith("/")) {'
            'location.replace("index.html" + location.search + location.hash);'
            '}</script>'
        )
        if "<head>" not in html:
            raise RuntimeError("Missing homepage head")
        output.write_text(html.replace("<head>", "<head>" + redirect, 1), encoding="utf8")
    elif output != old:
        # Keep bookmarks working under the GitHub Pages project prefix.
        url = f"./{old.stem}/"
        old.write_text(
            '<!doctype html><meta charset="utf-8"><title>Page moved</title>'
            f'<link rel="canonical" href="{url}">'
            f'<script>location.replace("{url}" + location.search + location.hash)</script>'
            f'<meta http-equiv="refresh" content="0;url={url}">'
            f'<a href="{url}">Open the new page</a>', encoding="utf8")


if __name__ == "__main__":
    with TemporaryDirectory(dir=root) as directory:
        stage = Path(directory)
        stage_pages(stage / "content")
        config = stage / "mkdocs.yml"
        base = (root / config.name).read_text(encoding="utf8")
        config.write_text(base.rstrip() + "\nnav: " + json.dumps(navigation) + "\n", encoding="utf8")
        subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict",
                        "-f", str(config), "-d", str(root / "site")], check=True)
        for name in pages:
            check_page(root / "site", name)
