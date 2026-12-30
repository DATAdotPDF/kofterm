# bash v5/kofi.sh PASSO LARGURA AMOSTRAS PASTA : renderiza o KOFI recortado em 3 filas
P=$(cygpath -m "$PWD"); r(){ D:/Blender/blender.exe -b --factory-startup -P v5/render.py -- kofi "$P/v5/$5" $1 $2 $3 $4 $6 > v5/log_k$1.txt 2>&1; grep -E "Error: |PRONTO" v5/log_k$1.txt; }
python v5/cena.py; r 0 1036 $1 $2 $4 $3 & r 1036 2074 $1 $2 $4 $3 & r 2074 3112 $1 $2 $4 $3 & wait; echo FIMK
