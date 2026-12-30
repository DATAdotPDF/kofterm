# bash v5/amostra.sh "quadros" colunas : tres navegadores ao mesmo tempo
python v5/sombra.py >/dev/null; rm -rf v5/f; IFS=, read -ra Q <<< "$1"; for k in 0 1 2; do L=""; for ((i=k;i<${#Q[@]};i+=3)); do L=$L,${Q[$i]}; done; node v5/rend5.mjs x ${L#,} .3333 85 2 k & done; wait; bash v5/folha.sh "$1" $2
