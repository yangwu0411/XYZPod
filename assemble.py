"""Combine the two original downloads locally, without overwriting installed apps."""
import hashlib
from pathlib import Path
import sys
import zipfile

ADDON_HASHES = {'Brick-Pro': '8b97b824601e3432158dbb1d87f568826bbe939b75c9ff05ab1ec59a15361008', 'Smart-Pro-S': 'd7aa4dd869d78d50e6ffded9d1436988a8e42b663734b90463d36dd1be98df99'}
models = {
    'brick': ('Brick-Pro', 'WPE', 'WPE-0.3.2.zip',
              'e3b7f555e5c2f8b7c0e2f459a9f74655481006c757826b6ee8867aedc1b46b1f'),
    'smart': ('Smart-Pro-S', 'WPESmart', 'WPE-Browser-for-Trimui-smart-pro-s-2.54.4-preview.1.zip',
              '29099d0088ab2e9550db66f01c54b559000a46d81e4f07220802d76ffa51ba63'),
}
if len(sys.argv)!=2 or sys.argv[1] not in models:
    sys.exit('Usage: python3 assemble.py brick | smart')
model, folder, archive, digest = models[sys.argv[1]]
addon = 'XYZPod-'+model+'-v1.0.0.zip'
for name, expected in [(archive,digest),(addon,ADDON_HASHES[model])]:
    with open(name,'rb') as f:
        h=hashlib.sha256()
        for block in iter(lambda:f.read(1048576),b''):
            h.update(block)
    if h.hexdigest()!=expected:
        sys.exit('SHA256 mismatch: '+name)
out=Path('XYZPod-'+model)
out.mkdir(exist_ok=False)
with zipfile.ZipFile(archive) as browser, zipfile.ZipFile(addon) as pod:
    marker=next(n for n in browser.namelist() if n.endswith(folder+'/bin/wpe-tsp'))
    prefix=marker[:-len('bin/wpe-tsp')]
    for info in browser.infolist():
        if info.is_dir() or not info.filename.startswith(prefix):
            continue
        rel=info.filename[len(prefix):]
        if rel in ['config.json','icon.png','launch.sh','settings.conf','fonts.conf'] or rel.endswith('.log'):
            continue
        target=out/'Apps'/folder/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(browser.read(info))
        target.chmod(0o755)
    pod.extractall(out)
    (out/'Apps/XYZPod/launch.sh').chmod(0o755)
print(out/'Apps')
