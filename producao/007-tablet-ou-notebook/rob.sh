for m in "g 1920 1080" "v 1080 1920"; do for r in "0 62" "1464 1518" "2006 2076"; do python3 robo.py $m $r; done; done
python3 robo.py p 480 480 0 2250; echo FIM
