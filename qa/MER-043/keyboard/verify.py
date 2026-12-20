"""Fail closed on capture drift. This never writes to the supplied input."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

def check(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit("Unrecognized offline capture. Stop and reconcile " + path.name)
    return data

qa = Path(__file__).resolve().parent
source = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    (out / 'assets').mkdir()
    for name, digest in [
        ('index.html','195a5cc95ff673e5411af49f8c9da836e3460490dbdcf64971fa22e180d42cb4'),
        ('assets/style.css','8c1f259fa24f83f271be3586991b8cc37e86e5963cf14c99884ab9ec44ff69a5'),
    ]:
        (out / name).write_bytes(check(source / name, digest))
    subprocess.run(['git','apply',str(qa/'focus.patch')], cwd=tmp, check=True)
    check(out/'index.html','80dae03dab9de01f4f83f7f7dcd7b9019c57100ed407d312e99504cd9a004739')
    print('PASS input and patched byte identity')
    if sys.argv[2:] != ['--hash-only']:
        subprocess.run([sys.executable,str(qa/'keyboard.py'),tmp], check=True)
