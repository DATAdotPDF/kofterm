# bash v5/rascunho.sh NUMERO
python v5/sombra.py; rm -rf v5/f; f(){ for k in $(seq 20); do node v5/rend5.mjs $1,$2,2 0 .6666667 82 2 k > v5/log_r$1.txt 2>&1 && return; done; echo FALHOU $1; }; f 0 1036 & (sleep 1; f 1036 2074) & (sleep 2; f 2074 3112) & wait; n=$(ls v5/f | wc -l); echo "$n de 1556"; [ $n = 1556 ] || { echo PAROU; exit 1; }
sed -i "s#previa/rascunho_v5[^ ]*.mp4#previa/rascunho_v5_$1.mp4#" v5/junta.sh; bash v5/junta.sh; V=previa/rascunho_v5_$1.mp4; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $V; ffmpeg -hide_banner -i $V -vn -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Int|True)"
ffmpeg -v error -y -i $V -vf "fps=1/1.3,scale=213:-1,tile=9x9" -frames:v 1 v5/folha.jpg; echo FECHOU
