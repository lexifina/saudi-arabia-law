"""Recreate the companion basic laws added next to the Basic Law of Governance (stdlib only).

    python -X utf8 tools/constitution/append.py SRC_DIR <law> [--write]     law: shura | cm | allegiance

Fetches the Bureau of Experts (laws.boe.gov.sa) page of the law from its Internet Archive copy (iaget.py; the portal
itself does not answer from outside the Kingdom), parses the issuing instrument and the articles (boe.py), and builds
the text in force today: the portal prints each article as first issued and lists the amendments under it; where an
amendment gives the article's new wording ("بالنص الآتي") that wording replaces it (current.py). Writes
الأنظمة/<folder>/ (preamble.md, article-NNN.md, structure.md where the law has chapters, README.md) and checks that
every file holds exactly the derived text.
"""
import json, re, subprocess, sys
from pathlib import Path
T = Path(__file__).resolve().parent
ROOT = T.parents[1]
sys.path.insert(0, str(T))
import boe, current  # noqa: E402

LAWS = {
    'shura': ('b5cf540a-e6ac-426a-b348-a9a700f163de', 'نظام-مجلس-الشورى'),
    'cm': ('93e87aa7-f344-4711-b97c-a9a700f1662b', 'نظام-مجلس-الوزراء'),
    'allegiance': ('3213c2f6-eaf8-45dc-8f8c-a9a700f167ee', 'نظام-هيئة-البيعة'),
}
README = {}


def build(src, law):
    lid, folder = LAWS[law]
    page = Path(src) / f'boe-{law}.html'
    if not page.exists():
        subprocess.run([sys.executable, str(T / 'iaget.py'), f'https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/{lid}/1', str(page)], check=True)
    d = boe.parse(str(page))
    pre = d['preamble'].split('id="divLawText">', 1)[-1].strip()
    pre = '\n'.join(l for l in pre.split('\n') if not l.startswith('<div'))
    title = d['title']
    if pre.endswith(title): pre = pre[:-len(title)].rstrip()
    files = {'preamble.md': pre + '\n'}
    cur = current.current(d)
    struct = []
    for i, (a, (h, t)) in enumerate(zip(d['articles'], cur), 1):
        files[f'article-{i:03d}.md'] = f'# {h}\n\n{t}\n'
        for c in a.get('chapter_before') or []:
            struct.append(f'{c} [article {i:03d}]')
    if struct:
        files['structure.md'] = '\n'.join(struct) + '\n'
    return folder, files, d


if __name__ == '__main__':
    src, law = sys.argv[1], sys.argv[2]
    folder, files, d = build(src, law)
    out = ROOT / 'الأنظمة' / folder
    if '--write' in sys.argv:
        out.mkdir(parents=True, exist_ok=True)
        for f, t in files.items():
            (out / f).write_text(t, 'utf-8', newline='\n')
    ok = sum((out / f).exists() and (out / f).read_text('utf-8') == t for f, t in files.items())
    print(f'{d["title"]}: {len(d["articles"])} articles; {ok}/{len(files)} files match the derived text')
