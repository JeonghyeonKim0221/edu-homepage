"""Build the portfolio with Python's standard library only."""
from pathlib import Path
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '_site'
SECTIONS = ('research', 'teaching', 'lectures', 'projects', 'insights')

def read_post(path):
    raw = path.read_text(encoding='utf-8-sig')
    m = re.match(r'\A---\n(.*?)\n---\n(.*)\Z', raw, re.S)
    if not m:
        raise ValueError(f'{path.name}: missing JSON metadata block')
    try:
        meta = json.loads(m[1])
    except json.JSONDecodeError as e:
        raise ValueError(f'{path.name}: invalid JSON metadata: {e}') from e
    if not isinstance(meta, dict) or meta.get('section') not in SECTIONS:
        raise ValueError(f'{path.name}: invalid section')
    if not isinstance(meta.get('title'), str) or not meta['title'].strip():
        raise ValueError(f'{path.name}: title is required')
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', path.stem):
        raise ValueError(f'{path.name}: use lowercase letters, digits and hyphens')
    if any(not isinstance(meta.get(k, ''), str) for k in ('date','category','summary','image','url')):
        raise ValueError(f'{path.name}: metadata fields must be strings')
    attachments = meta.get('attachments', [])
    if not isinstance(attachments, list) or any(not isinstance(a,dict) or not isinstance(a.get('title'),str) or not isinstance(a.get('url'),str) for a in attachments):
        raise ValueError(f'{path.name}: invalid attachments')
    return meta, m[2].lstrip('\n')

def main():
    collections = {k: [] for k in SECTIONS}
    posts = []
    for path in sorted((ROOT/'posts').glob('*.md')):
        meta, body = read_post(path)
        section = meta['section']
        if meta.get('draft', False) is True:
            continue
        rec = {k: meta.get(k,'') for k in ('title','date','category','summary','image','url')}
        rec.update(id=path.stem, body=f'posts/{path.name}', attachments=meta.get('attachments',[]))
        collections[section].append(rec)
        posts.append((path.name, body))
    for name in ('profile','career'):
        json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8-sig'))
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    for name in ('index.html','style.css','script.js','404.html','robots.txt'):
        shutil.copy2(ROOT/name, OUT/name)
    (OUT/'.nojekyll').touch()
    shutil.copytree(ROOT/'editor', OUT/'editor')
    for name in ('images','files'):
        if (ROOT/name).is_dir():
            shutil.copytree(ROOT/name, OUT/name, ignore=shutil.ignore_patterns('.gitkeep'))
        else:
            (OUT/name).mkdir()
    (OUT/'data').mkdir(); (OUT/'posts').mkdir()
    for name in ('profile','career'):
        shutil.copy2(ROOT/'data'/f'{name}.json',OUT/'data'/f'{name}.json')
    for k, items in collections.items():
        items.sort(key=lambda p:(p['date'],p['id']), reverse=True)
        (OUT/'data'/f'{k}.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for name, body in posts:
        (OUT/'posts'/name).write_text(body,encoding='utf-8')
    print(f'Built {len(posts)} posts in {OUT}')

if __name__ == '__main__': main()
