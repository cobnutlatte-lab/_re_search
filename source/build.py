"""source/의 파일을 합쳐 저장소 맨 위의 index.html을 만든다. 사용법: python3 source/build.py"""
import base64, glob, json, os
S = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: open(os.path.join(S, n), encoding='utf-8').read()
img = {}
for f in sorted(glob.glob(S + '/img/*.webp')) + [S + '/img/paper.jpg', S + '/img/cork.jpg']:
    n, e = os.path.splitext(os.path.basename(f))
    img[n] = f"data:image/{'jpeg' if e == '.jpg' else 'webp'};base64," + base64.b64encode(open(f, 'rb').read()).decode()
h = rd('index.src.html')
h = h.replace('/*HOT*/', '{ l: %s, p: %s }' % (rd('hot_l.json'), rd('hot_p.json')))
h = h.replace('/*SITES*/', '\n' + rd('sites.js'))
h = h.replace('/*DATA*/', '\n' + rd('data.js')).replace('/*IMG*/', '\nconst IMG = {\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in img.items()) + '\n};\n')
open(os.path.join(S, '..', 'index.html'), 'w', encoding='utf-8').write(h); print(len(h) // 1024, 'KB')
