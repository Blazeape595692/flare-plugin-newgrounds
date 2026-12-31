#!/usr/bin/env python3
"""Build a personal Newgrounds plugin package that can show your own favourites.

Usage:  python3 tools/build_personal.py YOUR_NEWGROUNDS_USERNAME

Your favourites live on <you>.newgrounds.com, and Flare only lets a plugin reach
addresses its manifest names exactly. This builds the normal plugin plus that one
address and a "Faves" tab on your profile, into
dist/dev.flareplugins.newgrounds-<version>-personal.fpp (next to the public package).

The username only goes into the package you build; nothing is written to the
repository. Install the personal package instead of the public one, and rebuild it
after each update.
"""

import json
import os
import re
import shutil
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.dirname(HERE)
ROOT = os.path.dirname(PLUGIN)
sys.path.insert(0, ROOT)
import pack  # noqa: E402  (the repository's packer: file list and checks)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    user = sys.argv[1].strip().lstrip("@").lower()
    if not re.fullmatch(r"[a-z0-9_-]{1,64}", user):
        sys.exit("That doesn't look like a Newgrounds username.")
    origin = f"https://{user}.newgrounds.com"

    with tempfile.TemporaryDirectory() as tmp:
        work = os.path.join(tmp, "flare-plugin-newgrounds")
        shutil.copytree(PLUGIN, work, ignore=shutil.ignore_patterns(".git", "tools", "README.md"))
        path = os.path.join(work, "manifest.json")
        with open(path, encoding="utf-8") as f:
            manifest = json.load(f)
        perms = manifest.setdefault("permissions", {})
        perms["httpOrigins"] = sorted(set(perms.get("httpOrigins", [])) | {origin})
        tabs = manifest["platform"].setdefault("profileTabs", [])
        if not any(t.get("id") == "faves" for t in tabs):
            tabs.append({"id": "faves", "title": "Faves", "icon": "Heart"})
        with open(path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
            f.write("\n")

        os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
        output = os.path.join(ROOT, "dist", f"{manifest['id']}-{manifest['version']}-personal.fpp")
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
            for name in pack.collect(work):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_STORED
                info.flag_bits |= 0x800
                with open(os.path.join(work, name), "rb") as f:
                    archive.writestr(info, f.read())
    print(os.path.relpath(output, ROOT))
    print(f"Adds {origin} and a Faves tab on your profile. Install this instead of the public package.")


if __name__ == "__main__":
    main()
