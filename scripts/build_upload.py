"""生成独立上传包，并在临时目录解压检查执行依赖。"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import validate


def build():
    target = validate.ROOT / "dist"
    (target / "upload").mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target) as staging:
        stage = Path(staging)
        bundle = stage / "maxhub-upload.zip"
        with ZipFile(bundle, "w", ZIP_DEFLATED) as combined:
            for skill in validate.SKILL_DIRS:
                single = stage / (skill.name + ".zip")
                with ZipFile(single, "w", ZIP_DEFLATED) as archive:
                    for item in sorted(skill.rglob("*")):
                        if item.is_symlink() or not item.is_file():
                            continue
                        if (item.suffix in (".md", ".yaml") or item.name == "_meta.json"
                                or item.relative_to(skill).as_posix() == "scripts/request.py"):
                            archive.write(item, item.relative_to(skill))
                with ZipFile(single) as archive:
                    installed = stage / skill.name
                    archive.extractall(installed)
                for check in validate.CHECKS.values():
                    check(installed)
                combined.write(single, single.name)
        if validate.results:
            raise SystemExit(validate.results)
        for skill in validate.SKILL_DIRS:
            single = stage / (skill.name + ".zip")
            single.replace(target / "upload" / single.name)
        bundle.replace(target / bundle.name)
    print(f"已解压校验并打包 {len(validate.SKILL_DIRS)} 个技能")


if __name__ == "__main__":
    build()
