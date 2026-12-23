"""Check bilingual content and build two self-contained downloads (Python 3.9+)."""
import csv
import io
import json
import posixpath
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "v1.1.0"
OUT = ROOT / "dist"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_links(files):
    for path, content in files.items():
        if path.endswith(".md"):
            for link in re.findall(r"\]\(([^)]+)\)", content):
                if link.startswith(("https://", "#")):
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
                require(target in files, f"{path} links to missing {link}")


def table_headers(text):
    headers = []
    width = None
    for line in text.splitlines():
        if not line.startswith("|"):
            width = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if width is None:
            headers.append(cells)
            width = len(cells)
        require(len(cells) == width, f"Column count mismatch in {line}")
    return headers


def local_guide(text):
    result = []
    for line in text.splitlines():
        if line.startswith(("[![", "[English](", "[简体中文](", "[Release history]", "[更新记录]")):
            continue
        if line.startswith("|"):
            line = line.rsplit("|", 2)[0].rstrip() + " |"
        result.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(result).strip()) + "\n"


def build(source, schema, index, lang):
    stem = f"long-form-novel-templates-{VERSION}-{lang}"
    guide = ["README.md", "README.zh-CN.md"][index]
    example = "examples/" + guide
    html = source["continuity.html"].replace(
        '<html lang="en">', f'<html lang="{lang}" data-start="{lang}">', 1
    )
    require('data-start="' in html, "Missing editor language marker")
    files = {
        guide: local_guide(source[guide]),
        example: re.sub(r" · \[.*?\]\(\./README.*?\)", "", source[example], count=1),
        "continuity.html": html,
        "LICENSE": source["LICENSE"],
    }
    templates = sorted(p for p in source if p.startswith("templates/")
                       and p.endswith(".zh-CN.md") == bool(index))
    require(len(templates) == len(schema) == 8, "Expected eight sheets")
    for n, path in enumerate(templates, 1):
        require(path.startswith(f"templates/{n:02}-"), path)
        files[path] = source[path]
        cols = [t["cols"][index] for t in schema[n - 1]["tables"]]
        require(table_headers(files[path]) == cols * 2, f"Editor/table mismatch in {path}")
        for j, header in enumerate(cols):
            stream = io.StringIO(newline="")
            csv.writer(stream).writerow(header)
            suffix = ["-items", "-clues"][j] if len(cols) == 2 else ""
            files[f"csv/{Path(path).stem}{suffix}.csv"] = "\ufeff" + stream.getvalue()
    check_links(files)
    archive = OUT / (stem + ".zip")
    with zipfile.ZipFile(archive, "w") as z:
        for path, content in sorted(files.items()):
            info = zipfile.ZipInfo(f"{stem}/{path}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, content.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, f"Bad ZIP: {archive}")
    print(archive.name, len(files), "files")


if __name__ == "__main__":
    source = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
              for pattern in ("*.md", "templates/*.md", "examples/*.md", "LICENSE", "continuity.html")
              for p in ROOT.glob(pattern)}
    check_links(source)
    for guide in ("README.md", "README.zh-CN.md"):
        for lang in ("en", "zh-CN"):
            url = f"/download/{VERSION}/long-form-novel-templates-{VERSION}-{lang}.zip"
            require(url in source[guide], f"Download missing in {guide}")
    schema = json.loads(source["continuity.html"].split('id="schema">', 1)[1].split("</script>", 1)[0])
    OUT.mkdir(exist_ok=True)
    for index, language in enumerate(("en", "zh-CN")):
        build(source, schema, index, language)
