"""Revisa la vitrina pública antes de publicarla.

Uso: python tests/publication-check.py [archivo-de-terminos-bloqueados]

El archivo opcional lista, uno por línea, términos que no pueden aparecer
(por ejemplo, nombres de clientes). Vive fuera de este repositorio, para no
publicar justamente lo que se quiere proteger.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
allowed_root = {'.git', '.gitignore', 'LICENSE', 'README.md', 'docs', 'img', 'tests'}
for path in root.iterdir():
    assert path.name in allowed_root, f'Archivo no previsto en la raíz: {path.name}'

allowed_ext = {'.md', '.webp', '.svg', '.py', ''}
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
for path in files:
    assert path.suffix.lower() in allowed_ext, f'Tipo de archivo no previsto: {path.relative_to(root)}'

blocked = [
    (r'[A-Za-z]:\\|\\\\[A-Za-z]', 'ruta local o de red'),
    (r'[?&](?:v|admin|s)=', 'parámetro de acceso de la app'),
    (r'/consola|reportes-app|domains/', 'ruta interna del servidor'),
    (r'-----BEGIN .*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16}', 'credencial'),
]
phone = re.compile(r'\+?\d[\d ]{9,}\d')  # solo en textos: los SVG tienen coordenadas
emails_ok = {'hola@report-ar.com'}

extra = []
if len(sys.argv) > 1:
    extra = [t.strip().lower() for t in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()
             if t.strip() and not t.startswith('#')]
else:
    print('Aviso: sin archivo de términos bloqueados; no se buscaron nombres de clientes.')

texts = [p for p in files if p.suffix.lower() in {'.md', '.svg', ''}]
for path in texts:
    text = path.read_text(encoding='utf-8')
    rel = path.relative_to(root)
    for pattern, what in blocked:
        assert not re.search(pattern, text), f'{what} en {rel}'
    if path.suffix.lower() == '.md':
        assert not phone.search(text), f'número de teléfono en {rel}'
    for email in re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', text):
        assert email.lower() in emails_ok, f'correo no previsto en {rel}: {email}'
    low = text.lower()
    for term in extra:
        assert term not in low, f'término bloqueado en {rel}'

readme = (root / 'README.md').read_text(encoding='utf-8')
for target in re.findall(r'(?:src|srcset)="([^"]+)"|\]\(((?!https?:|mailto:|#)[^)]+)\)', readme):
    target = next(t for t in target if t)
    assert (root / target).exists(), f'Enlace roto en README.md: {target}'

print(f'Vitrina revisada: {len(files)} archivos, sin referencias privadas detectadas'
      f'{", " + str(len(extra)) + " términos bloqueados" if extra else ""}.')
