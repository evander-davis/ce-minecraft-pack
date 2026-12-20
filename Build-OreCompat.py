"""Build the data-only C&E ore generation addon for NeoForge 1.21.1.

Almost Unified handles drops and recipes. Override duplicate biome additions by
ID before mining dimension multipliers run, including non-vanilla ore features.
"""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

# Keep Mekanism lead, tin and uranium, Oritech nickel and platinum, and
# Occultism silver. The IE excavator deposits are independent of normal ores.
DISABLED = {
    "modern_industrialization": [
        f"{prefix}ore_generator_{metal}"
        for prefix in ("", "deepslate_")
        for metal in ("lead", "tin", "nickel", "uranium")
    ],
    "immersiveengineering": ["lead", "nickel", "deep_nickel", "silver", "uranium"],
    "tfmg": ["lead_ore", "nickel_ore"],
    "iceandfire": ["silver_ore"],
}
VERSION = "1.0.0"


def build():
    metadata = f"""modLoader="lowcodefml"
loaderVersion="[4,)"
license="MIT"

[[mods]]
modId="ce_ore_compat"
version="{VERSION}"
displayName="C&E Ore Compatibility"
"""
    for mod in (*DISABLED, "oritech", "mekanism", "occultism"):
        metadata += f"""
[[dependencies.ce_ore_compat]]
modId="{mod}"
type="required"
versionRange="[0,)"
ordering="AFTER"
side="BOTH"
"""
    files = {
        "META-INF/neoforge.mods.toml": metadata,
        "pack.mcmeta": {"pack": {"pack_format": 48, "description": "C&E ore generation"}},
        # Retain Oritech crystals, using the same host ore as ordinary veins.
        "data/oritech/worldgen/configured_feature/uranium_patch.json": {
            "type": "oritech:uranium_patch",
            "config": {
                "number": 5,
                "blockId": "mekanism:deepslate_uranium_ore",
                "crystalId": "oritech:uranium_crystal",
            },
        },
    }
    for mod, features in DISABLED.items():
        for feature in features:
            files[f"data/{mod}/neoforge/biome_modifier/{feature}.json"] = {"type": "neoforge:none"}
    path = Path(__file__).resolve().parent / "mods" / f"ce_ore_compat-{VERSION}.jar"
    with ZipFile(path, "w") as addon:
        for name, data in files.items():
            content = data if isinstance(data, str) else json.dumps(data)
            addon.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    build()
