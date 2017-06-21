"""Write الأنظمة/النظام-الأساسي-للحكم/notes.json: the Bureau of Experts' publication record and its amendment notes
for the Basic Law of Governance, verbatim (stdlib only).

    python -X utf8 tools/constitution/basic_notes.py SRC_DIR
"""
import json, re, subprocess, sys
from pathlib import Path
T = Path(__file__).resolve().parent
sys.path.insert(0, str(T))
import boe  # noqa: E402
URL = 'https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/16b97fcb-4833-4f66-8531-a9a700f161b6/1'
src = Path(sys.argv[1]); page = src / 'boe-basic.html'
if not page.exists():
    subprocess.run([sys.executable, str(T / 'iaget.py'), URL, str(page)], check=True)
s = page.read_text('utf-8')
meta = re.sub(r'\s+', ' ', boe.txt(s[:s.find('id="divLawText"')]))
m = re.search(r'تاريخ الإصدار (\S+) هـ الموافق : (\S+) مـ تاريخ النشر (\S+) هـ الموافق : (\S+) مـ الحالة (\S+)', meta)
assert m, 'metadata not found'
d = boe.parse(str(page))
notes = [{'provision': 'النظام (whole law)',
          'note': f'تاريخ الإصدار {m.group(1)} هـ الموافق : {m.group(2)} مـ؛ تاريخ النشر {m.group(3)} هـ الموافق : {m.group(4)} مـ؛ الحالة {m.group(5)}؛ أمر ملكي رقم أ/90 بتاريخ 27 / 8 / 1412',
          'source': URL}]
for a in d['articles']:
    for n in a['notes']:
        notes.append({'provision': a['h'].strip(), 'note': n, 'source': URL})
out = T.parents[1] / 'الأنظمة' / 'النظام-الأساسي-للحكم' / 'notes.json'
out.write_text(json.dumps({'status': [], 'notes': notes}, ensure_ascii=False, indent=2) + '\n', 'utf-8', newline='\n')
print(len(notes), 'notes; all verbatim from the portal page')
