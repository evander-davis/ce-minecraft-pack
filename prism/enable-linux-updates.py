#!/usr/bin/env python3
"""Connect an existing C&E Prism instance to the published pack. Run once with Prism closed."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import urllib.request

PACK = 'https://evander-davis.github.io/ce-minecraft-pack/pack.toml'
HOOK = r'\"$INST_JAVA\" -jar packwiz-installer-bootstrap.jar ' + PACK
BOOT = 'packwiz-installer-bootstrap.jar'
URL = 'https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/' + BOOT
SHA = 'a8fbb24dc604278e97f4688e82d3d91a318b98efc08d5dbfcbcbcab6443d116c'
# Back up only exact superseded builds from earlier imports.
LEGACY = {
    'xycraft_override-0.7.53.jar': ('sha256', 'e14989bbb0ebcbfd45e248f5b301607688d22bf164ca1f60a3d721e71c6feae1'),
    'cc-tweaked-1.21.1-forge-1.120.2.jar': ('sha512', '009fcf48b7d123018a61b2c55f0fede7dd1f6a6325226bf9cc926342185ca8a7e059e13662816d24595aac243abf622b682583631cfe42c3757505b2e864ff73'),
    'owo-lib-neoforge-0.12.15.5-beta.1+1.21.jar': ('sha1', '48dda11a6710591cf162bdbedf982ea21dd1f2ed')
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def locate(folder):
    for root in (folder, folder.parent, folder.parent.parent):
        if (root/'instance.cfg').is_file() and (root/'mmc-pack.json').is_file():
            for sub in ('minecraft', '.minecraft'):
                game = root/sub
                if (game/'mods').is_dir() and any((game/'mods').glob('ce-loot-integration-*.jar')):
                    return root, game
    return None


def choose(path):
    if path:
        result = locate(path.expanduser().resolve())
        require(result, 'Select the C&E instance folder containing instance.cfg or its mods folder.')
        return result
    options = set()
    for base in (Path(os.getenv('XDG_DATA_HOME', str(Path.home()/'.local/share')))/'PrismLauncher',
                 Path.home()/'.var/app/org.prismlauncher.PrismLauncher/data/PrismLauncher'):
        for f in (base/'instances').glob('*/instance.cfg'):
            pair = locate(f.parent.resolve())
            if pair:
                options.add(pair)
    options = sorted(options)
    if not options:
        result = locate(Path(input('Paste your Prism C&E instance folder or mods folder path. ').strip()).expanduser().resolve())
        require(result, 'No matching C&E instance found.')
        return result
    if len(options) == 1:
        return options[0]
    for n, (root, _) in enumerate(options, 1):
        print(n, root)
    selection = input('Choose the number of your C&E multiplayer instance. ').strip()
    require(selection.isdigit() and 1 <= int(selection) <= len(options), 'Cancelled.')
    return options[int(selection)-1]


def setting(text, key, value):
    pattern = r'(?m)^' + re.escape(key) + r'=.*$'
    line = key + '=' + value
    if re.search(pattern, text):
        return re.sub(pattern, lambda _: line, text)
    return text.replace('[General]\n', '[General]\n' + line + '\n', 1)


def write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    os.replace(tmp.name, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('instance', nargs='?', type=Path)
    parser.add_argument('--check', action='store_true', help='Report settings without writing or downloading')
    args = parser.parse_args()
    root, game = choose(args.instance)
    cfg, meta, boot = root/'instance.cfg', root/'mmc-pack.json', game/BOOT
    mods = game/'mods'
    for p in (cfg, meta, game, mods, boot, game/'packwiz.json'):
        require(not p.is_symlink(), 'Review the linked path first: ' + str(p))
    config = cfg.read_text()
    require('[General]\n' in config, 'Expected a Prism instance.cfg.')
    original_meta = meta.read_bytes()
    raw = json.loads(original_meta)
    parts = {c['uid']: c for c in raw['components']}
    require(parts.get('net.minecraft', {}).get('version') == '1.21.1', 'Expected Minecraft 1.21.1.')
    loader = parts.get('net.neoforged', {})
    version = loader.get('version')
    require(version in ('21.1.244','21.1.268'), 'Set NeoForge 21.1.268 in Prism and retry.')
    before = dict(re.findall(r'(?m)^([a-zA-Z0-9]+)=(.*)$', config))
    previous = before.get('PreLaunchCommand', '')
    valid = boot.is_file() and hashlib.sha256(boot.read_bytes()).hexdigest() == SHA
    managed = (game/'packwiz.json').is_file()
    print('Instance', root)
    print('NeoForge', version, '| published baseline 21.1.268')
    print('Packwiz bootstrap', 'verified' if valid else 'different or missing')
    print('Pre-launch override', before.get('OverrideCommands', 'unset'))
    print('Pre-launch command', 'matches Linux hook' if previous == HOOK else
          'uses release URL' if PACK in previous else 'other command' if previous else 'empty')
    print('Packwiz state', 'present' if managed else 'absent')
    print('XyCraft modules', ', '.join(p.name for p in sorted(mods.glob('xycraft*.jar'))) or 'none')
    if args.check and managed:
        index_hash = json.loads((game/'packwiz.json').read_text()).get('indexFileHash', {}).get('value')
        print('Last successful Packwiz index', index_hash)
    edits = {}
    updated = setting(setting(config,'OverrideCommands','true'),'PreLaunchCommand',HOOK)
    updated = updated.replace('notes=Private editable copy. No automatic pack updates.',
                              'notes=Automatically updated with Packwiz before each launch.')
    if config != updated:
        edits[cfg] = updated.encode()
    if version != '21.1.268':
        loader['version'] = '21.1.268'
        edits[meta] = (json.dumps(raw,indent=2)+'\n').encode()
    old = []
    for name, (alg, digest) in LEGACY.items():
        f = mods/name
        if f.exists():
            require(not f.is_symlink() and hashlib.new(alg,f.read_bytes()).hexdigest() == digest,
                    'Review modified legacy file first: ' + name)
            old.append(f)
    if valid and not edits and not old:
        print('Automatic updates already configured. Launch this instance and check Packwiz output.')
        return
    print('Planned Linux hook', HOOK)
    print('Files to update', [p.name for p in edits] + ([] if valid else [BOOT]))
    print('Superseded unmanaged mods to back up', [p.name for p in old])
    if args.check:
        return
    if previous and previous != HOOK:
        print('This replaces the current pre-launch command. Keep custom hooks if you depend on them.')
    print('Close Minecraft and quit Prism completely. Your previous settings will be backed up.')
    require(input('Type APPLY to continue. ').strip() == 'APPLY', 'No changes.')
    if not valid:
        with urllib.request.urlopen(URL, timeout=60) as response:
            data = response.read(2_000_000)
        require(hashlib.sha256(data).hexdigest() == SHA, 'Unexpected bootstrap content. No changes.')
        edits[boot] = data
    require(config == cfg.read_text() and meta.read_bytes() == original_meta,
            'Instance changed while open. Quit Prism and retry.')
    backup = Path(tempfile.mkdtemp(prefix='ce-before-sync-',dir=root))
    for f in [cfg,meta,boot]+old:
        if f.exists():
            shutil.copy2(f, backup/f.name)
    print('Backup', backup)
    changed = []
    try:
        for f, content in edits.items():
            write(f,content)
            changed.append(f)
        for f in old:
            f.rename(backup/f.name)
            changed.append(f)
    except BaseException:
        for f in reversed(changed):
            if (backup/f.name).exists():
                shutil.copy2(backup/f.name, f)
            else:
                f.unlink(missing_ok=True)
        raise
    print('Open Prism and launch the same instance with Java 21. Wait for Packwiz to finish.')


if __name__ == '__main__':
    main()
