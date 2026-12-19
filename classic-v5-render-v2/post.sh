#!/bin/bash
cd /home/claude/classic-v5/v2
while [ ! -f out/done.txt ]; do sleep 15; done
mkdir -p dia
for i in $(seq 0 15); do
  a=$(python3 -c "print(round(-36 + 72*$i/15, 2))"); n=$(printf %02d $i)
  python3 ring2.py dia/d$n.png 1080 810 8 $a dia > dia/log$n.txt 2>&1
  python3 wb2.py frames/raw$n.png dia/d$n.png frames/f$n.png >> dia/log$n.txt
done
python3 - <<'PY'
from PIL import Image
import shutil
P='page/'
Image.open('out/hero_rgba.png').save(P+'hero.webp', quality=88, method=5)
for i in range(16):
    n=f'{i:02d}'
    Image.open(f'frames/f{n}.png').save(P+f'f{n}.webp', quality=86, method=5)
    m=Image.open(f'masks/m{n}.png').convert('RGBA'); a=m.split()[3]
    Image.merge('RGBA',(a,a,a,a)).save(P+f'm{n}.webp', quality=80, method=5)
print('webp done')
PY
echo POSTDONE > out/post.txt
