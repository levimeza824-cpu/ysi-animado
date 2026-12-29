# arregla.sh: empareja lo que falte, rehace solo los trozos con planos corregidos y graba la escena de los ojos
for k in $(cat l_par.txt) b8 x1 x2 x3 x4 x5; do [ -s vid/par/$k.mp4 ] || echo $k; done | xargs -r -P 4 -I{} sh -c 'python3 empareja_h.py vid/crudo/{}.mp4 vid/par/_{}.mp4 && mv vid/par/_{}.mp4 vid/par/{}.mp4'
echo PAR
mkdir -p sal/viejo
(for k in $T; do echo "trozo $k yt"; [ -s sal/sig_$k.mp4 ] && echo "trozo $k sig"; done) > l_t.txt
while read a k r; do mv sal/${r}_$k.mp4 sal/viejo/ 2>/dev/null; done < l_t.txt
(sed 's/^/monta.py /; s/ 0\([0-9]\) / \1 /' l_t.txt; for q in a i0 i1 i2 b; do echo ojos.py $q; done) | xargs -P 4 -L1 python3
echo LISTO; ls sal | wc -l
