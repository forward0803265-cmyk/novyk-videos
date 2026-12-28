v=$1;n=$2;printf "file p0.mp4\nfile p1.mp4\n" > $v/l.txt
ffmpeg -y -v error -f concat -safe 0 -i $v/l.txt -i $v/mix3.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $n.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $n.mp4
ffmpeg -y -v error -i $n.mp4 -vf "fps=1/1.6,scale=200:-1,tile=12x2" -frames:v 1 $v/fim.jpg
