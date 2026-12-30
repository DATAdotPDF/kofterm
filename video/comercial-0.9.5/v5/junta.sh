rm -rf v5/s; mkdir v5/s; python - <<'P'
import os
for i,f in enumerate(sorted(os.listdir('v5/f'))): os.link('v5/f/'+f,'v5/s/%05d.jpg'%i)
P
ffmpeg -v error -y -framerate 15 -i v5/s/%05d.jpg -i v5/som.wav -vf "scale=1280:720,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='RASCUNHO':x=w-tw-16:y=h-46:fontsize=22:fontcolor=white@0.65,format=yuv420p" -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 192k -movflags +faststart previa/rascunho_v5_4.mp4
