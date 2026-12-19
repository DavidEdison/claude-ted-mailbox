#!/bin/bash
cd /home/claude/classic-v5/render
python3 ring.py out/hero_rgba.png 1600 1200 400 0 > out/hero.log 2>&1
python3 compose.py out/hero_rgba.png out/hero_stage.png
for i in $(seq 0 15); do
  a=$(python3 -c "print(round(-36 + 72*$i/15, 2))")
  python3 ring.py frames/f$(printf %02d $i).png 720 540 96 $a > frames/log$i.txt 2>&1
done
echo DONE > out/done.txt
