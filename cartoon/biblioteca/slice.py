import json, subprocess, os, urllib.request
found = json.load(open('found.json'))
skip = {'panela', 'margarina', 'melancia'}  # recast: old voice will be replaced
B = 'https://github.com/wildranktv-dev/wildrank-pipeline/releases/download'
res = {}
for who, (slug, vname) in found.items():
    if who in skip: continue
    try:
        tl = json.load(urllib.request.urlopen(f'{B}/{slug}/{slug}_timeline.json'))
    except Exception as e:
        print('no timeline', slug, e); continue
    lines = [l for l in tl if l.get('who') == who and 'start' in l]
    if not lines: print('no line', who, slug); continue
    lines.sort(key=lambda l: -min(l['end'] - l['start'], 6))
    l = lines[0]
    src = f'rel/{slug}_mix.wav'
    if not os.path.exists(src):
        r = subprocess.run(['curl', '-sSLf', '-o', src, f'{B}/{slug}/{slug}_mix.wav'])
        if r.returncode:
            # fall back to the video's own audio
            vids = json.loads(subprocess.run(['gh', 'api', f'repos/wildranktv-dev/wildrank-pipeline/releases/tags/{slug}', '--jq', '[.assets[].name|select(endswith(".mp4"))]'], capture_output=True, text=True).stdout or '[]')
            if not vids: print('no audio', slug); continue
            subprocess.run(['curl', '-sSLf', '-o', src + '.mp4', f'{B}/{slug}/{vids[0]}'])
            src = src + '.mp4'
    out = f'/home/claude/canal/biblioteca/voz/{who}.mp3'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(max(0, l['start'] - 0.1)), '-to', str(l['end'] + 0.25), '-i', src,
                    '-ac', '1', '-b:a', '96k', '-af', 'afade=t=out:st=0:d=0.01', out], check=True)
    res[who] = dict(slug=slug, voice=vname, text=l['text'])
    print(who, slug, l['text'][:50])
json.dump(res, open('samples.json', 'w'), ensure_ascii=False, indent=1)
