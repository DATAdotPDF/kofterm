# bash v5/final.sh : KOFI em 1080p, 30 qps; 2 filas (3 estouram a memoria da placa de video e ficam 3x mais lentas); continua de onde parou
P=$(cygpath -m "$PWD"); export PERS=1 CONTINUA=1
r(){ D:/Blender/blender.exe -b --factory-startup -P v5/render.py -- kofi "$P/v5/kf" $1 $2 1 1920 32 > v5/log_f$1.txt 2>&1; grep -E "Error: |PRONTO" v5/log_f$1.txt; }
r 0 1556 & r 1556 3112 & wait; ls v5/kf | wc -l
