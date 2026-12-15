import argparse
import json
import re
import sys
from pathlib import Path


def parse_version(version):
    match = re.fullmatch(r"(\d+(?:\.\d+)*)(?:-([0-9A-Za-z.-]+))?", version)
    if not match:
        raise ValueError(f"Unsupported version format: {version}")
    core = tuple(int(part) for part in match.group(1).split("."))
    prerelease = match.group(2)
    if prerelease is None:
        return (core, 1, ())
    parts = tuple(
        (0, int(part)) if part.isdigit() else (1, part)
        for part in prerelease.split(".")
    )
    return (core, 0, parts)


def update_manifest(manifest, release, *, allow_prerelease=False):
    checkver = manifest["checkver"]
    jsonpath = checkver.get("jsonpath", "$.tag_name")
    if not jsonpath.startswith("$.") or "." in jsonpath[2:]:
        raise ValueError(f"Unsupported jsonpath: {jsonpath}")
    field = jsonpath[2:]
    candidate = release.get(field) or ""
    match = re.fullmatch(checkver["regex"], candidate)
    if (
        release["draft"]
        or (release["prerelease"] and not allow_prerelease)
        or not match
    ):
        kind = "release" if allow_prerelease else "stable release"
        raise ValueError(f"Expected a {kind}, got {candidate or release['tag_name']}")

    version = match.group(1)
    if parse_version(version) <= parse_version(manifest["version"]):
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--prerelease", action="store_true")
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if update_manifest(
        manifest,
        json.load(sys.stdin),
        allow_prerelease=args.prerelease,
    ):
        args.manifest.write_text(json.dumps(manifest, indent=4) + "\n", encoding="utf-8")
