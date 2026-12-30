cd /home/claude/w8
for s in dia qled mini oled noite reflexo brilho sofal lado tarde parada marca controle pix noite_m qled_m mini_m oled_m lado_m parada_m dia_m; do
 [ -f H/$s.png ] || { python3 cena8.py $PWD/H/_a.png 1920 1080 24 $s L >/dev/null 2>&1; mv H/_a.png H/$s.png; date +"%T $s" >>H/log; }
 case $s in *_m) [ $s = noite_m ] || continue;; esac
 [ -f H/v_$s.png ] || { python3 cena8.py $PWD/H/_a.png 1240 1278 24 $s >/dev/null 2>&1; mv H/_a.png H/v_$s.png; date +"%T v_$s">>H/log; }
done
MOV=36 python3 cena8.py $PWD/H/movL 1280 720 12 dia L >/dev/null 2>&1; MOV=36 python3 cena8.py $PWD/H/movV 900 928 12 dia >/dev/null 2>&1; echo FIM >>H/log
