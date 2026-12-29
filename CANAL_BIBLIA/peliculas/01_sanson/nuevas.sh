# nuevas.sh: dibuja los trozos que faltan (escenas.py lista), 4 a la vez; retoma si se corta. Con "sinA" deja fuera la pelea
[ -s vid/par/y27.mp4 ] || { for k in y26 y27; do python3 empareja_h.py vid/crudo/$k.mp4 vid/par/_$k.mp4 && mv vid/par/_$k.mp4 vid/par/$k.mp4 & done; wait; }
python3 escenas.py lista | { [ "$1" = sinA ] && grep -v "nuevo A" || cat; } | xargs -P 4 -L1 python3; echo LISTO
