"""Build both offline packages from verified upstream archives. Python 3.9+."""
from pathlib import Path
import hashlib,sys,zipfile,stat
source=Path(sys.argv[1])
out=Path(sys.argv[2])
out.mkdir(exist_ok=True,parents=True)
excluded=set('libMemAdapter.so libVE.so libawh264.so libcdc_base.so libvdecoder.so libvideoengine.so libcwrapper.so liblogwrapper.so'.split())
for model,old,new,name,sha in [
 ('Brick-Pro','WPE','XYP','WPE-0.3.2.zip','e3b7f555e5c2f8b7c0e2f459a9f74655481006c757826b6ee8867aedc1b46b1f'),
 ('Smart-Pro-S','WPESmart','XYPSmart','WPE-Browser-for-Trimui-smart-pro-s-2.54.4-preview.1.zip','29099d0088ab2e9550db66f01c54b559000a46d81e4f07220802d76ffa51ba63')]:
 archive=source/name
 assert hashlib.sha256(archive.read_bytes()).hexdigest()==sha
 dest=out/('XYZPod-'+model+'-v1.0.1.zip')
 def put(path,data):
  assert path.startswith('Apps/') and '..' not in path.split('/') and path not in z.namelist()
  i=zipfile.ZipInfo(path,(2026,12,16,0,0,0))
  i.external_attr=(stat.S_IFREG|0o755)<<16
  z.writestr(i,data,zipfile.ZIP_DEFLATED,compresslevel=3)
 with zipfile.ZipFile(archive) as a,zipfile.ZipFile(dest,'w') as z:
  for i in a.infolist():
   if i.is_dir() or not i.filename.startswith(old+'/'):continue
   rel=i.filename[len(old)+1:]
   if Path(rel).name in excluded or not (rel.startswith(('lib/','libexec/','share/','licenses/','smartpros-egl/','mpv/licenses/')) or rel in ('bin/wpe-tsp','settings.default.conf','mpv/ca-certificates.crt')):continue
   data=a.read(i)
   if data.startswith(b'\x7fELF'):
    data=data.replace(('/mnt/SDCARD/Apps/'+old).encode(),('/mnt/SDCARD/Apps/'+new).encode())
   put('Apps/'+new+'/'+rel,data)
  for rel in 'Import/README.txt base.js catalog.json channels.html config.json controls.js controls.so home.html icon.png launch.sh library.py'.split():
   put('Apps/XYZPod/'+rel,(Path(model)/'Apps/XYZPod'/rel).read_bytes())
  for rel in ['WPE-LICENSE.txt','SOURCES.md','README.md']:
   put('Apps/XYZPod/'+rel,Path(rel).read_bytes())
 with zipfile.ZipFile(dest) as z:
  assert z.testzip() is None
  for f in ('bin/wpe-tsp','lib/ld-linux-aarch64.so.1','libexec/wpe-webkit-2.0/WPEWebProcess','libexec/wpe-webkit-2.0/WPENetworkProcess','lib/libWPEWebKit-2.0.so.1','mpv/ca-certificates.crt'):
   assert z.getinfo('Apps/'+new+'/'+f).file_size>100
  print(model,len(z.namelist()),sum(i.file_size for i in z.infolist()),dest.stat().st_size,flush=True)
