"""Build locally from the same source as GitHub Actions."""
from pathlib import Path
import hashlib, re, sys, subprocess, tempfile, shutil
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
src = root / 'src'
version = (root / 'VERSION').read_text().strip()
if not re.fullmatch(r'[0-9]+(?:\.[0-9]+){2,3}', version):
    raise SystemExit('Invalid VERSION')
dest = root / 'dist'
dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=dest) as tmp:
    work = Path(tmp)
    pwa = work / 'pwa'
    pwa.mkdir()
    def render(name):
        return (src / name).read_text().replace('__VERSION__', version)

    html = render('index.html')
    (work / 'LingLong-WMS.html').write_text(html)
    (work / 'LingLong-Local.py').write_text(render('LingLong-Local.py.in'))
    page = html.replace('<title>', render('pwa/head.html') + '<title>', 1)
    (pwa / 'index.html').write_text(page)
    for file in (src / 'pwa').iterdir():
        if file.suffix in {'.png', '.webmanifest'}:
            shutil.copyfile(file, pwa / file.name)
    worker = render('pwa/sw.js')
    digest = hashlib.sha256(worker.encode())
    for file in sorted(pwa.iterdir()):
        digest.update(file.read_bytes())
    (pwa / 'sw.js').write_text(worker.replace('__CACHE__', digest.hexdigest()[:16]))
    for name in ('LICENSE','COMMERCIAL.md','THIRD-PARTY-NOTICES.md'):
        shutil.copyfile(root / name, work / name)
    shutil.copyfile(root / 'docs/guide.md', work / 'README.md')
    subprocess.run([sys.executable, str(root / 'tests/smoke.py'), str(work), version], check=True)
    with ZipFile(work / 'LingLong-WMS.zip', 'w', ZIP_DEFLATED) as z:
        for f in sorted(work.rglob('*')):
            if f.is_file() and f.suffix != '.zip':
                name = f.relative_to(work).as_posix()
                if name.endswith(('.html','.xlsx')) and '/' not in name:
                    name = f'{f.stem}-V{version}{f.suffix}'
                z.write(f, name)
    for name in ['LingLong-WMS.html','LingLong-Template.xlsx','LingLong-Delta.xlsx','LingLong-WMS.zip']:
        (work / name).replace(dest / name)
