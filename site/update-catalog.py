"""Validate local PNG paths and regenerate the browser catalog. Run from any directory."""
import json, re, struct
from pathlib import Path
root=Path(__file__).resolve().parent
catalog=json.loads((root/'catalog.json').read_text(encoding='utf-8'))
assert catalog['schemaVersion']==1
seen=set()
for p in catalog['pages']:
    assert p['id'] not in seen, f"Duplicate ID: {p['id']}"
    seen.add(p['id'])
    for key,folder in [('imageUrl','artwork'),('thumbnailUrl','thumbnails')]:
        assert re.fullmatch(folder+r'/[A-Za-z0-9._-]+\.png',p[key]),p[key]
        with (root/p[key]).open('rb') as f: header=f.read(24)
        assert header[:8]==b'\x89PNG\r\n\x1a\n' and header[12:16]==b'IHDR',p[key]
        if key=='imageUrl': assert struct.unpack('>II',header[16:24])==(p['width'],p['height']),p[key]
(root/'catalog.js').write_text('window.DOODLE_CATALOG = '+json.dumps(catalog['pages'],ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print(f'Validated {len(seen)} records and regenerated catalog.js.')
