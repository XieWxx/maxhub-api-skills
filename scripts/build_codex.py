"""从多平台源文件生成 Codex 专用 ZIP，不改变源目录。"""
import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

import yaml

from validate import LISTING_FIELDS

ROOT = Path(__file__).resolve().parents[1]


def build(validator=None):
    output = ROOT / "dist" / "maxhub-codex.zip"
    output.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp)
        skills = sorted(ROOT.glob("maxhub-*/SKILL.md"))
        if not skills:
            raise ValueError("找不到 Skill")
        with ZipFile(stage / output.name, "w", ZIP_DEFLATED) as archive:
            for entry in skills:
                folder = entry.parent
                _, header, body = entry.read_text(encoding="utf-8").split("---\n", 2)
                meta = yaml.safe_load(header)
                for key in ("slug", "displayName", *LISTING_FIELDS):
                    meta["metadata"][key] = meta.pop(key)
                if meta["name"] != folder.name or meta["metadata"]["slug"] != folder.name:
                    raise ValueError(f"{folder.name} 的 name、slug 与安装目录不一致")
                rendered = "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n" + body
                if validator:
                    check = stage / folder.name
                    check.mkdir()
                    (check / "SKILL.md").write_text(rendered, encoding="utf-8")
                    subprocess.run([sys.executable, validator, check], check=True)
                archive.writestr(f"{folder.name}/SKILL.md", rendered)
                for file in sorted(folder.rglob("*")):
                    if file == entry or not file.is_file() or file.is_symlink():
                        continue
                    relative = file.relative_to(folder).as_posix()
                    if file.suffix in {".md", ".yaml"} or file.name == "_meta.json" or relative == "scripts/request.py":
                        archive.write(file, file.relative_to(ROOT))
        (stage / output.name).replace(output)
    print(f"{len(skills)} 个 Skill 已打包至 {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validator", type=Path, help="Codex quick_validate.py 路径")
    build(parser.parse_args().validator)
