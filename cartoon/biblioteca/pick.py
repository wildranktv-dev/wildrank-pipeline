import json, re, glob, subprocess, os, urllib.request
cast = json.load(open('/home/claude/wildrank-pipeline/cartoon/cast.json'))
def epnum(s): return int(re.match(r'ep(\d+)', s).group(1))
files = sorted(glob.glob('rel/*_voices.txt'), key=lambda p: -epnum(os.path.basename(p)))
found = {}
for f in files:
    slug = os.path.basename(f)[:-11]
    for ln in open(f).read().split('\n'):
        if ':' not in ln: continue
        who, v = [x.strip() for x in ln.split(':', 1)]
        cur = (cast.get(who) or {}).get('voice_name')
        if who not in found and (cur is None or cur == v):
            found[who] = (slug, v)
print(json.dumps(found, ensure_ascii=False, indent=0))
json.dump(found, open('found.json', 'w'), ensure_ascii=False)
