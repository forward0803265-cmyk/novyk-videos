for s in duo nb nb_m tabtec tabtec_m cad cad_m tabnao ler ler_m caneta caneta_m kit conv conv_m; do
 [ -f H/$s.png ] || { python3 cena7.py $PWD/H/_a.png 1920 1080 32 $s L >/dev/null 2>&1; mv H/_a.png H/$s.png; date +"%T $s" >>H/log; }
 case $s in *_m);;*) [ -f H/v_$s.png ] || { python3 cena7.py $PWD/H/_a.png 1240 1278 32 $s >/dev/null 2>&1; mv H/_a.png H/v_$s.png; date +"%T v_$s">>H/log; };;esac
done; echo FIM >>H/log
