import json, re, sys
AR = 'ً-ْـ'
def norm(s):
    s = re.sub('[' + AR + ']', '', s)
    s = re.sub('[إأآا]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه')
    s = re.sub(r'[^\w]', '', s)
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
    return s
def newtext(note):
    m = re.search(r'بالنص الآتي\s*:?\s*(.*)$', note, re.S) or re.search(r'بالنص الاتي\s*:?\s*(.*)$', note, re.S)
    if not m: return None
    t = m.group(1).strip()
    t = re.sub(r'^["“(]\s*', '', t); t = re.sub(r'\s*[")”]\s*\.?\s*$', '', t)
    t = re.sub(r'^"?المادة [^:]{2,25}:\s*', '', t)
    return t.strip()
def current(d):
    out = []
    for a in d['articles']:
        t = a['text']
        for n in a['notes']:
            x = newtext(n)
            if x and '....' not in x: t = x
        out.append((a['h'].rstrip('.').strip(), t))
    return out
def site(path):
    L = open(path, encoding='utf-8').read().splitlines()
    arts = {}; cur = None
    for l in L:
        if re.match(r'^المادة\s*(\(\d+\)|[^\s]+.*)\s*:?$', l) and len(l) < 40: cur = l; arts[cur] = []; continue
        if cur and l in ('عن المجلس',): cur = None
        if cur: arts[cur].append(l)
    return [(k, ' '.join(v)) for k, v in arts.items()]
if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    c = current(d); s = site(sys.argv[2])
    print(len(c), len(s))
    ok = 0
    for (h, t), (h2, t2) in zip(c, s):
        t2 = re.sub(r'\(\*\).*$', '', t2)
        if norm(t) == norm(t2): ok += 1
        else: print('DIFF', h, '|', t[:120], '||', t2[:120])
    print(f'{ok}/{len(c)} match')
