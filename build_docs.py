from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
pages = {
    "index.md": "home",
    "docs/contribute.md": "contribute",
    "Knowledge/Standards.md": "standards",
    "docs/blender/openings.md": "blender-openings",
    "docs/blender/lod.md": "blender-lod",
    "docs/giants-editor/spacing.md": "giants-editor-spacing",
    "docs/shaders/snow.md": "shaders-snow",
    "docs/shaders/decals.md": "shaders-decals",
    "docs/scripting/fences.md": "scripting-fences",
    "docs/mapping/foliage.md": "mapping-foliage",
    "docs/troubleshooting/diagnosis.md": "troubleshooting-diagnosis",
}
cms_base = "https://app.pagescms.org/github/CRSDesignFS/FS_moddingKnowledgeBase/main/file/"


def stage_pages(content):
    # Preserve repository paths so GitHub edit links point at the originals.
    entries = json.loads((root / ".pages.yml").read_text(encoding="utf8"))["content"]
    for name, slug in pages.items():
        if [e["path"] for e in entries if e["name"] == slug] != [name]:
            raise ValueError(f"Check Pages CMS mapping for {slug}: expected {name}")
        source = root / name
        if source.resolve() != source:
            raise ValueError(name)
        target = content / name
        target.parent.mkdir(parents=True, exist_ok=True)
        # Keep the editor button out of the source Markdown and the CMS editor.
        body = source.read_text(encoding="utf-8-sig").rstrip()
        button = f'<a class="md-button" href="{cms_base}{slug}">Edit in Pages CMS</a>'
        target.write_text(f"{body}\n\n---\n\n{button}\n", encoding="utf8")


if __name__ == "__main__":
    with TemporaryDirectory(dir=root) as directory:
        stage = Path(directory)
        stage_pages(stage / "content")
        config = stage / "mkdocs.yml"
        shutil.copyfile(root / config.name, config)
        subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict",
                        "-f", str(config), "-d", str(root / "site")], check=True)
        for name in pages:
            html = (root / "site" / Path(name).with_suffix(".html")).read_text(encoding="utf8")
            if "/edit/main/" + name not in html:
                raise RuntimeError(f"Missing GitHub edit link for {name}")
            if f'href="{cms_base}{pages[name]}"' not in html:
                raise RuntimeError(f"Missing Pages CMS edit link for {name}")
