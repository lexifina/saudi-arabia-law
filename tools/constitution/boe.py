"""Parse a BOE LawDetails page (Internet Archive copy): preamble, articles (text as first issued) and the amendment
notes BOE lists under each changed article."""
import re, html, json, sys
def txt(h):
    h = re.sub(r'(?i)<br\s*/?>|</p>|</div>|</li>|</tr>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in t.splitlines() if l.strip())
def parse(path):
    s = open(path, encoding='utf-8').read()
    s = s[s.find('id="divLawText"'):]
    head = s[:s.find('class="article_item')]
    title = txt(re.search(r'<h3 class="center">(.*?)</h3>', head, re.S).group(1))
    arts = []
    body = s[s.find('<div class="article_item'):]
    end = body.find('<div class="system_terms_footer')
    body = body[:end] if end > 0 else body
    parts = re.split(r'<div class="article_item no_alternate ?(changed-article)?\s*">', '<div class="article_item no_alternate ">' + body.split('class="article_item', 1)[1].split('>', 1)[1] if False else body)
    chunks = re.split(r'(<div class="article_item no_alternate ?(?:changed-article)?\s*">)', body)
    pend_ch = []
    for i in range(1, len(chunks), 2):
        c = chunks[i + 1]
        changed = 'changed-article' in chunks[i]
        h = txt(re.search(r'<h3 class="center">(.*?)</h3>', c, re.S).group(1))
        pops = re.findall(r'<div class="article_item_popup">\s*<h3>.*?</h3>\s*<div class="HTMLContainer">(.*?)</div>', c, re.S)
        c2 = re.sub(r'<div style="display: none;".*?</div>\s*</div>\s*</div>', '', c, flags=re.S) if pops else c
        m = re.search(r'<div class="HTMLContainer">(.*?)</div>', c2, re.S)
        tail = c2[m.end():] if m else ''
        chap = [txt(x) for x in re.findall(r'<h3 class="center">(.*?)</h3>', tail, re.S)]
        arts.append({'h': h, 'text': txt(m.group(1)) if m else '', 'changed': changed, 'notes': [txt(x) for x in pops], 'chapter_before': pend_ch})
        pend_ch = chap
    first = re.findall(r'<h3 class="center">(.*?)</h3>', s[s.find('system_title'):s.find('class="article_item')], re.S)
    if arts: arts[0]['chapter_before'] = [txt(x) for x in first]
    pre = txt(head)
    return {'title': title, 'preamble': pre, 'articles': arts}
if __name__ == '__main__':
    d = parse(sys.argv[1])
    print(d['title'], len(d['articles']), sum(a['changed'] for a in d['articles']), sum(len(a['notes']) for a in d['articles']))
    json.dump(d, open(sys.argv[1] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
