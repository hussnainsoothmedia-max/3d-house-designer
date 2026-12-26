#!/bin/bash
# Renders every image on the site, then grades and writes them to src/assets/renders. Existing files in ./out are skipped.
# On four CPU cores this takes a few hours. SCALE=0.25 ./render.sh gives quick drafts.
cd "$(dirname "$0")"; P=venv/bin/python; O=out; S=${SCALE:-1}; mkdir -p $O
px(){ awk "BEGIN{print int($1*$S/2)*2}"; }
# L view light width height samples exposure name mode | C scene view width height samples exposure name mode
L(){ [ -f $O/$7.png ] || $P run_lw.py $1 $2 $(px $3) $(px $4) $5 $6 $O/$7.png $8; }
C(){ [ -f $O/$7.png ] || $P run_sc.py $1 $2 $(px $3) $(px $4) $5 $6 $O/$7.png $8; }
W=1920; H=1080
L front dusk 2560 1440 1 0 lw-plot plot; L front dusk 2560 1440 1 0 lw-lines lines; L frontm dusk 1080 1620 1 0 lw-lines-m lines; L elev day 2880 900 1 0 lw-elevation lines
L front dusk 2560 1440 24 0 lw-mass mass; L front dusk 2560 1440 32 0 lw-clay clay; L detail dusk $W $H 24 0 lw-detail-clay clay
L front dusk 2560 1440 72 .9 lw-front-dusk; L frontm dusk 1080 1620 64 .9 lw-front-dusk-m; L front day 2560 1440 40 .15 lw-front-day
L interior dusk $W $H 48 0 lw-interior-dusk; L interior day $W $H 48 .8 lw-interior-day; L side dusk $W $H 40 .9 lw-side-dusk; L side day $W $H 40 .1 lw-side-day
L aerial day $W $H 40 .35 lw-aerial-day; L aerial dusk $W $H 40 1.3 lw-aerial-dusk; L rear dusk $W $H 40 1.2 lw-rear-dusk; L rear day $W $H 40 .2 lw-rear-day; L detail dusk $W $H 40 .8 lw-detail
for v in main b d; do C court $v $W $H 40 .35 court-$v; done; C court main $W $H 24 0 court-clay clay
for v in main b d; do C salt $v $W $H 40 -.25 salt-$v; done; C salt main $W $H 24 0 salt-clay clay
for v in main b d; do C gables $v $W $H 40 .8 gables-$v; done; C gables main $W $H 24 0 gables-clay clay
for v in main b d; do C room $v $W $H 40 .3 room-$v; done; C room main $W $H 24 0 room-clay clay
for v in main b d; do C pavilion $v $W $H 40 .9 pavilion-$v; done; C pavilion main $W $H 24 0 pavilion-clay clay
$P post.py $O ../src/assets/renders
