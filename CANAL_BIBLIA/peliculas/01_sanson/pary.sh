# pary.sh: empareja el avance de los clips nuevos que no hablan (l_y.txt)
cat l_y.txt | xargs -P 4 -I{} sh -c '[ -s vid/par/{}.mp4 ] || { python3 empareja_h.py vid/crudo/{}.mp4 vid/par/_{}.mp4 && mv vid/par/_{}.mp4 vid/par/{}.mp4; }'; echo LISTO
