from pathlib import Path
import csv, io, re, json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
s=root/'skills'
expected={'year-traces','year-graphics','year-experiment','data-visualisation','editorial-design','art-direction','data-motion','narrative-scrollytelling'}
assert {x.name for x in s.iterdir()}==expected
for n in sorted(expected):
 p=s/n/'SKILL.md'
 text=p.read_text()
 assert text.startswith('---\nname: '+n+'\n') and 'description:' in text.split('---',2)[1]
 for path in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)',text):
  if not re.match(r'^https?://',path): assert (p.parent/path).exists(),(n,path)
a=s/'year-graphics/assets'
h=(a/'year.html').read_text()
m=re.search(r'(?m)^const demo=(.*), short=(.*), skills=(.*), \$=id=>document\.getElementById\(id\)$',h)
assert m and len(json.loads(m[3]))==3
for i,n in enumerate(['year-traces','year-graphics','year-experiment']):
 assert json.loads(m[3])[i]==(s/n/'SKILL.md').read_text()
assert json.loads(m[1]).strip()==(a/'example.csv').read_text().strip()
assert json.loads(m[2]).strip()==(a/'starter.csv').read_text().strip()
rows=list(csv.DictReader(io.StringIO(json.loads(m[2]))))
topics=[x['topic'] for x in rows]
times=[int(x['time'][:2])*60+int(x['time'][3:]) for x in rows]
assert len(rows)==3 and len(set(topics))==2 and topics[0]==topics[2]!=topics[1] and times[2]-times[0]==9
assert len(list(a.glob('*.svg')))==5
for f in a.glob('*.svg'):
 data=f.read_text()
 assert ET.fromstring(data).tag.endswith('svg')
 assert not re.search(r'<script|<foreignObject|(?:href|src)="https?://',data)
assert "default-src 'none'" in h and not re.search(r'<(?:script|img)[^>]+src="https?://|\bfetch\(',h)
for p in (a/'year.html',a/'day.html',a/'starter.csv',a/'example.csv'):
 assert not re.search(r'/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|BEGIN .*PRIVATE KEY|api_key[=:]|text_samples',p.read_text()),p.name
print('PASS: 8 skills, 3 synchronized downloads, 5 SVG, fictional fixture 3/2/9, offline policy')
