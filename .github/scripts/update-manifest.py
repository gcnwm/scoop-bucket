import json
import re
import sys
from pathlib import Path


def update_manifest(manifest, release):
    match = re.fullmatch(manifest["checkver"]["regex"], release["tag_name"])
    if release["draft"] or release["prerelease"] or not match:
        raise ValueError(f"Expected a stable release, got {release['tag_name']}")

    version = match.group(1)
    if tuple(map(int, version.split("."))) <= tuple(
        map(int, manifest["version"].split("."))
    ):
        return False

    digests = {
        asset["browser_download_url"]: asset.get("digest")
        for asset in release["assets"]
    }
    for arch, artifact in manifest["architecture"].items():
        template = manifest["autoupdate"]["architecture"][arch]["url"]
        url = template.replace("$version", version)
        digest = digests.get(url.split("#", 1)[0]) or ""
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
            raise ValueError(f"Missing SHA-256 for {arch}: {url}")
        artifact.update(url=url, hash=digest.removeprefix("sha256:"))
    manifest["version"] = version
    return True


if __name__ == "__main__":
    path = Path(sys.argv[1])
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if update_manifest(manifest, json.load(sys.stdin)):
        path.write_text(json.dumps(manifest, indent=4) + "\n", encoding="utf-8")
