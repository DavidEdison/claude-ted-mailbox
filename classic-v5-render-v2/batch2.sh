#!/bin/bash
cd /home/claude/classic-v5/v2
python3 ring2.py out/hero_raw.png 1440 1080 384 0 full 0.1,0.9,0.02,0.98 > out/hero.log 2>&1
python3 wb.py out/hero_raw.png out/hero_rgba.png >> out/hero.log
python3 compose.py out/hero_rgba.png out/hero_stage.png
for i in $(seq 0 15); do
  a=$(python3 -c "print(round(-36 + 72*$i/15, 2))")
  n=$(printf %02d $i)
  python3 ring2.py frames/raw$n.png 1080 810 128 $a full 0.06,0.94,0.02,0.98 > frames/log$n.txt 2>&1
  python3 wb.py frames/raw$n.png frames/f$n.png >> frames/log$n.txt
  python3 ring2.py masks/m$n.png 1080 810 8 $a mask > masks/log$n.txt 2>&1
done
echo DONE > out/done.txt
