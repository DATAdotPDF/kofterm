# compoe os 3112 quadros finais em 1920x1080, 4 navegadores; continua de onde parou
f(){ for k in $(seq 30); do node v5/rend5.mjs $1,$2,1 0 1 95 1 kf > v5/log_q$1.txt 2>&1 && return; done; echo FALHOU $1; }
f 0 778 & (sleep 1; f 778 1556) & (sleep 2; f 1556 2334) & (sleep 3; f 2334 3112) & wait; n=$(ls v5/f | wc -l); echo "$n de 3112"
