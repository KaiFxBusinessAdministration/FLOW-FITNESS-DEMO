import re, json, pathlib
text = pathlib.Path('lighthouse-report.html').read_text(encoding='utf-8', errors='ignore')
m = re.search(r'(__LIGHTHOUSE_JSON__\s*=\s*)(\{.*?\});', text, re.S)
if not m:
    print('NOT_FOUND')
    raise SystemExit(1)
js = m.group(2)
data = json.loads(js)
for aid,a in data.get('audits', {}).items():
    score = a.get('score')
    if score is not None and score < 0.9:
        title = a.get('title')
        display = a.get('displayValue')
        print(f"{aid}: score={score} title={title} display={display}")
