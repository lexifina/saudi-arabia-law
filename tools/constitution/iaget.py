"""Fetch the latest Internet Archive copy (raw, id_) of a BOE LawDetails page; gunzip if needed."""
import urllib.request, json, sys, gzip, hashlib, time
h = {'User-Agent': 'Mozilla/5.0'}
u, out = sys.argv[1], sys.argv[2]
a = json.load(urllib.request.urlopen(urllib.request.Request('https://archive.org/wayback/available?url=' + u, headers=h), timeout=120))
c = a['archived_snapshots'].get('closest')
if not c: print('NONE', u); sys.exit(1)
ts = c['timestamp']
b = urllib.request.urlopen(urllib.request.Request(f'http://web.archive.org/web/{ts}id_/{u}', headers=h), timeout=180).read()
if b[:2] == b'\x1f\x8b': b = gzip.decompress(b)
open(out, 'wb').write(b)
print(out, ts, len(b), hashlib.sha256(b).hexdigest())
