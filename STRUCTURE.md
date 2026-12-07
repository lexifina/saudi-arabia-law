# Structure of saudi-arabia-law

Folder names are in Arabic, the language the law is written and searched in. Each provision is one file;
each change to a text is one commit, dated 12:00 Riyadh time on the day the change took effect (Hijri dates converted
to the Umm al-Qura calendar). `git log --follow <file>` gives a provision's history.

| Folder | What it holds | Path pattern |
| --- | --- | --- |
| `الأنظمة/` | laws (أنظمة) issued by royal decree, each with its amendments | `الأنظمة/<اسم النظام>/article-NNN.md` |
| `اللوائح/` | implementing regulations (اللوائح التنفيذية) | `اللوائح/<اسم اللائحة>/article-NNN.md` |
| `الأحكام-القضائية/` | court judgments, as published with names masked | `الأحكام-القضائية/<المحكمة>/<المدينة>/<السنة الهجرية>/<الشهر الهجري>/<رقم الحكم>.md`; an appeal judgment is `<رقم الحكم>-استئناف.md` |
| `تعليمات-البنك-المركزي/` | rules, instructions and circulars of the Saudi Central Bank (SAMA) in force, as its rulebook (rulebook.sama.gov.sa) publishes them in Arabic | `تعليمات-البنك-المركزي/<العنوان>.md` |
| `data/`, `tools/`, `visualisations/`, `vulnerabilities/` | tables, scripts and reports about the record | |

Inside a law's folder:

- `article-001.md`, `article-002.md`, ... one file per article; an inserted article is `article-NNN-bis.md`;
- `preamble.md` the title, decree and preamble; `structure.md` the parts and chapters with their first article.

A law's folder name is its Arabic title, words joined by hyphens (`الأنظمة/نظام-العمل/`). When two folders share a title,
the second gets its decree number (`نظام-السجل-التجاري-م-83`).

Every law commit carries the trailers `Kind:` (`law` for a first text, `amendment`, `correction`), `In-force:`
(Gregorian day) and `In-force-basis:` (the clause or record that gives that day). A text whose in-force day cannot
be read is not committed.

The English folder names used until 2026-11-26 (`labour-law/`, `law-m-38-1428/`, ...) were renamed in one commit,
file names unchanged; `data/paths.json` maps each old folder to its new one.

Judgments: one commit per decision (first instance and appeal separately), dated by the decision day (the portal's
Gregorian date, else its Hijri date converted). Judgments of personal-status courts and judgments about family
matters, minors or sexual offences are not included. Names are masked at the source and are never unmasked.

Sources and terms: the Ministry of Justice legal portal (laws.moj.gov.sa) and the Bureau of Experts portal
(laws.boe.gov.sa, read from Internet Archive copies). The Ministry's terms of use reserve reproduction of the
portal's content; laws and court rulings are excluded from copyright protection by the Saudi Copyright Law (art. 3),
and on that basis they are published here (decision of 2026-11-26).

Judgments added from December 2026 come from the same Ministry of Justice portal, read from a public copy of its API responses (Hugging Face dataset Faisal73/saudi-legal-text-snapshots, captured October 2026), because the portal rejects automated requests from here. Each such commit carries `Source-copy:` and `Source-copy-status:` trailers; a publication that holds a first-instance judgment and its appeal gives two files and two commits.
