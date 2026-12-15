import sys, json
sys.path.insert(0, '.')
import cairocffi as cairo
import design_cast as D
from PIL import Image
out = sys.argv[1]
L = D.cast_list()
meta = []
for i, (name, desc, fn) in enumerate(L, 1):
    seed = i * 7
    s = D.fit_scale(fn, seed, target_h=430, max_w=330)
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 420, 500)
    c = cairo.Context(S)
    fn(c, 210, 470, s, seed)
    p = f'/tmp/bib/{i:02d}.png'; S.write_to_png(p)
    Image.open(p).save(f'{out}/img/{i:02d}.webp', quality=88)
    meta.append(dict(n=i, name=name, desc=desc))
json.dump(meta, open('/tmp/bib/meta.json', 'w'), ensure_ascii=False, indent=1)
print(len(meta))
