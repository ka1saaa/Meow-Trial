#!/usr/bin/env python3
import argparse, hashlib, json, subprocess, zipfile
from pathlib import Path


def build(root, target, output, build_id):
    manifest = json.loads((root / 'build/package-manifest.json').read_text(encoding='utf-8'))[target]
    version = json.loads((root / 'VERSION.json').read_text(encoding='utf-8'))['version']
    source_commit = subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip()
    selected = {}
    for pattern in manifest['include']:
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                name = path.relative_to(root / manifest['strip_prefix']).as_posix()
                selected[name] = path.read_bytes()
    if not selected:
        raise RuntimeError('No files matched the package inputs')
    info = {'schema':'meow-build-info/v1','project':'Nightwatch','project_code':'NW-HANDOFF','target':target,'version':version,'build_id':build_id,'source_commit':source_commit,'fixture_scope':'packaging-structure-only','files':[{'path':k,'sha256':hashlib.sha256(v).hexdigest(),'size':len(v)} for k,v in sorted(selected.items())]}
    selected['BUILD-INFO.json'] = (json.dumps(info, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode('utf-8')
    output.mkdir(parents=True, exist_ok=True)
    destination = output / ('handoff-' + target + '-' + version + '.zip')
    if destination.exists():
        raise FileExistsError(destination)
    with zipfile.ZipFile(destination, 'w', compression=zipfile.ZIP_STORED) as archive:
        for name, data in sorted(selected.items()):
            item = zipfile.ZipInfo(name, date_time=(2026,11,27,0,0,0))
            item.compress_type = zipfile.ZIP_STORED
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, data)
    return destination


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--target', choices=['web','client'], required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--build-id', required=True)
    a=p.parse_args()
    print(build(Path(__file__).resolve().parent.parent, a.target, a.out.resolve(), a.build_id))
