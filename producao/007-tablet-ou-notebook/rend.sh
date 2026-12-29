(python3 est7.py L render 0 1124 L0.mp4;python3 est7.py V render 0 1124 V0.mp4)&
(python3 est7.py L render 1124 9999 L1.mp4;python3 est7.py V render 1124 9999 V1.mp4)&
wait
for k in L V;do printf "file ${k}0.mp4\nfile ${k}1.mp4\n">$k.txt; ffmpeg -y -v error -f concat -i $k.txt -i audio.m4a -map 0:v -map 1:a -c copy -movflags +faststart $k.mp4;done; echo FIM
