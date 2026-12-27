for s in caixa tampa dupla perto cameras carga; do python3 cena.py /home/claude/r/tmp_$s.png 1188 2112 28 $s >/dev/null 2>&1 && mv tmp_$s.png F_$s.png && echo "$s $(date +%T)"; done
