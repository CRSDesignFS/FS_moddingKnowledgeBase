from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
pages = ("index.md", "docs/contribute.md", "Knowledge/Standards.md")


def stage_pages(content):
    # Preserve repository paths so GitHub edit links point at the originals.
    for name in pages:
        source = root / name
        if source.resolve() != source:
            raise ValueError(name)
        target = content / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)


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
