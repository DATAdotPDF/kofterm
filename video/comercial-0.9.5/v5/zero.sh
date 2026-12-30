mkdir -p v5/h; for f in $@; do mv v5/f/$f.jpg v5/h/$f.jpg; done
t(){ for k in 1 2 3; do node v5/rend5.mjs x ${1#0} 1 95 1 kf >/dev/null 2>&1; [ -f v5/f/$1.jpg ] && break; done; }
i=0; for f in $@; do t $f & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
for f in $@; do echo "$f $(ffmpeg -hide_banner -i v5/h/$f.jpg -i v5/f/$f.jpg -lavfi psnr -f null - 2>&1 | grep -o 'average:[^ ]*')"; done
