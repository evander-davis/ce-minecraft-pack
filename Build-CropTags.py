"""Build the C&E crop compatibility addon from a resolved pack's mods directory."""
import argparse
import hashlib
import json
from pathlib import Path
import tomllib
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
VERSION = "1.0.0"
SOURCES = ("mystical-agriculture", "mystical-agradditions", "mystical-extended-tier")
TAGS = ("item/seeds", "item/essences", "block/crops")


def build(resolved, output):
    # C&E limits crop registrations. Mandatory references to absent crops would
    # invalidate the whole group, including parent tags such as c:seeds.
    metadata = f"""modLoader="lowcodefml"
loaderVersion="[4,)"
license="MIT"

[[mods]]
modId="ce_crop_tags"
version="{VERSION}"
displayName="C&E Crop Tags"
"""
    groups = {f"data/mysticalagriculture/tags/{tag}.json": {} for tag in TAGS}
    for slug in SOURCES:
        with (ROOT / "mods" / f"{slug}.pw.toml").open("rb") as stream:
            mod = tomllib.load(stream)
        jar = resolved / mod["filename"]
        download = mod["download"]
        if hashlib.new(download["hash-format"], jar.read_bytes()).hexdigest() != download["hash"]:
            raise ValueError(f"Pack hash mismatch for {jar}")
        metadata += f"""
[[dependencies.ce_crop_tags]]
modId="{slug.replace('-', '')}"
type="required"
versionRange="[0,)"
ordering="AFTER"
side="BOTH"
"""
        with ZipFile(jar) as source:
            for path, entries in groups.items():
                tag = json.loads(source.read(path))
                if tag.get("replace") or tag.get("remove") or not tag["values"]:
                    raise ValueError(f"Review new tag semantics in {jar.name}: {path}")
                for entry in tag["values"]:
                    if not isinstance(entry, str) or not entry.startswith("mysticalagriculture:"):
                        raise ValueError(f"Unexpected crop reference in {path}: {entry}")
                    entries[entry] = {"id": entry, "required": False}

    resources = {
        "META-INF/neoforge.mods.toml": metadata,
        "pack.mcmeta": json.dumps({"pack": {"pack_format": 48, "description": "C&E Crop Tags"}}),
    }
    for path, entries in groups.items():
        resources[path] = json.dumps({"replace": True, "values": list(entries.values())})
    with ZipFile(output / f"ce_crop_tags-{VERSION}.jar", "w") as addon:
        for path, data in resources.items():
            addon.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resolved_mods", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "mods")
    args = parser.parse_args()
    build(args.resolved_mods, args.output)
