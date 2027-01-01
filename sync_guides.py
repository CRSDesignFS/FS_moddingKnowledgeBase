"""Generate Pages CMS entries from tracked guides in approved public sections."""
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parent
PUBLIC = {"general-tooling-and-setup", "vehicles-and-tools", "placeables-and-props", "map-making"}


def guide_path(name):
    parts = PurePosixPath(name).parts
    if len(parts) < 3 or parts[0] != "docs" or parts[1] not in PUBLIC or not name.endswith(".md"):
        return False
    stems = [*parts[2:-1], parts[-1][:-3]]
    return all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", s)
               and s not in {"project", "projects", "references", "index"}
               and not re.search(r"(^|-)(private|drafts?|internal|project-notes)(-|$)", s)
               for s in stems)


def label(stem):
    return stem.replace("-", " ").title()


def sync(root=ROOT):
    cms = json.loads((root / ".pages.yml").read_text(encoding="utf8"))
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "docs/"], cwd=root)
    guides = set()
    for name in tracked.decode().split("\0"):
        if not guide_path(name):
            continue
        source = root / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Invalid guide source: {name}")
        body = source.read_text(encoding="utf-8-sig")
        if body.startswith("---\n"):
            header = re.match(r"---\n(.*?)^---\s*$", body, re.M | re.S)
            if not header:
                raise ValueError(f"Check front matter: {name}")
            if re.search(
                r"(?im)^\s*(private|draft|internal|visibility|published)\s*:", header[1]
            ):
                raise ValueError(f"Review publication metadata before publishing {name}")
        guides.add(name)

    def retain(items):
        kept = []
        for item in items:
            if item["type"] == "group":
                item["items"] = retain(item["items"])
                if item["items"]:
                    kept.append(item)
            elif item["path"] == "index.md" or item["path"] in guides:
                kept.append(item)
                guides.discard(item["path"])
            elif not guide_path(item["path"]):
                raise ValueError(f"Outside public guide sections: {item['path']}")
        return kept

    cms["content"] = retain(cms["content"])
    for name in sorted(guides):
        items = cms["content"]
        parts = PurePosixPath(name).with_suffix("").parts[1:]
        for i, part in enumerate(parts[:-1]):
            key = "-".join(parts[:i + 1])
            group = next((g for g in items if g["name"] == key and g["type"] == "group"), None)
            if group is None:
                group = dict(name=key, label=label(part), type="group", items=[])
                items.append(group)
            items = group["items"]
        title = label(parts[-1])
        heading = re.search(r"^# ([A-Za-z0-9 ]+)$", (root / name).read_text(encoding="utf8"), re.M)
        if heading and "-".join(heading[1].lower().split()) == parts[-1]:
            title = heading[1].strip()
        items.append(dict(name="-".join(parts), label=title, type="file", path=name,
                          fields=[dict(name="body", label="Page content", type="rich-text")]))
    return cms


if __name__ == "__main__":
    path = ROOT / ".pages.yml"
    result = sync()
    if result != json.loads(path.read_text(encoding="utf8")):
        path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
