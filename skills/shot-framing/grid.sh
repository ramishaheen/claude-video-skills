#!/bin/sh
# Draws the thirds grid on one frame of a video (or on a picture) so the framing can be checked.
# usage: sh grid.sh <video-or-picture> [out.png] [second]
set -e
IN=$1; OUT=${2:-grid.png}; AT=${3:-1}
[ -f "$IN" ] || { echo "usage: sh grid.sh <video-or-picture> [out.png] [second]" >&2; exit 2; }
case "$IN" in
  *.png|*.jpg|*.jpeg|*.webp) SEEK="" ;;
  *) SEEK="-ss $AT" ;;
esac
ffmpeg -v error -y $SEEK -i "$IN" -frames:v 1 \
  -vf "drawgrid=w=iw/3:h=ih/3:t=4:c=yellow@0.8" "$OUT"
echo "$OUT: eyes on the upper line? room ahead of the look? no text on the face?"
