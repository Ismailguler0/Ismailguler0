#!/bin/bash
set -e
cd /home/user/esik-araclar/meme
R=/home/user/Ismailguler0/.claude/skills/sekiz-bit-aksam-video/scripts
S=/tmp/claude-0/-home-user-Ismailguler0/7f5cfe57-830c-5aca-8aff-9dfb95ecb1bc/scratchpad
ENC="-c:v libx264 -preset slow -tune animation -crf 10 -maxrate 45M -bufsize 90M -profile:v high -level 4.2 -pix_fmt yuv420p -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart"
RENDER_CRF=0 RENDER_PRESET=ultrafast ../ana/bin/python $R/render8.py meme_kamp_iso.py video tmp_iso.mp4
../ana/bin/python $R/chipaudio.py meme_kamp_iso.py efekt_kamp.wav
../ana/bin/python muzik_kamp.py efekt_kamp.wav muzik_kamp.wav
ffmpeg -v error -y -i tmp_iso.mp4 -i efekt_kamp.wav $ENC /home/user/Ismailguler0/esik_meme_kamp_muziksiz.mp4
ffmpeg -v error -y -i tmp_iso.mp4 -i muzik_kamp.wav $ENC esik_meme_kamp_muzikli.mp4
cp esik_meme_kamp_muzikli.mp4 $S/
rm tmp_iso.mp4
echo HEPSI_BITTI
