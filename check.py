"""Every manifest parses and lists exactly the files its folder holds."""

import pathlib
import sys
import tomllib

root = pathlib.Path(__file__).parent
problems = []
folders = [p.parent for p in root.glob("*/zylora.template.toml")]
for folder in folders:
    manifest = tomllib.loads((folder / "zylora.template.toml").read_text(encoding="utf-8"))
    if manifest["template"]["id"] != folder.name:
        problems.append(f"{folder.name}: id does not match the folder name")
    listed = {f["path"] for f in manifest["files"]}
    present = {p.name for p in folder.iterdir() if p.name != "zylora.template.toml"}
    if listed != present:
        problems.append(f"{folder.name}: manifest lists {sorted(listed)}, folder has {sorted(present)}")
if not folders:
    problems.append("no templates found")
print("\n".join(problems) or f"{len(folders)} templates ok")
sys.exit(1 if problems else 0)
