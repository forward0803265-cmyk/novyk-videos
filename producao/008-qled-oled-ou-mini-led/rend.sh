cd /home/claude/w8
for k in L V; do rm -rf H/m30$k; mkdir H/m30$k; ffmpeg -v error -y -framerate 16.5 -i H/mov$k/%03d.jpg -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -q:v 2 H/m30$k/%03d.jpg; ls H/m30$k | wc -l; done
(python3 est8.py L render 0 1047 L0.mp4;python3 est8.py V render 0 1047 V0.mp4)&
(python3 est8.py L render 1047 9999 L1.mp4;python3 est8.py V render 1047 9999 V1.mp4)&
wait
for k in L V;do printf "file ${k}0.mp4\nfile ${k}1.mp4\n">$k.txt; ffmpeg -y -v error -f concat -i $k.txt -i audio.m4a -map 0:v -map 1:a -c copy -movflags +faststart $k.mp4;done; echo FIM
