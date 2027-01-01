# hoja.sh salida clip...: 6 cuadros por clip, una fila cada uno
o=$1; shift; n=0; a=""; f=""; for c in "$@"; do d=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $c); ffmpeg -v error -y -i $c -vf "fps=7/$d,scale=200:-2,tile=7x1" -frames:v 1 /tmp/claude-0/s/206803743164/scratchpad/h$n.png; a="$a -i /tmp/claude-0/s/206803743164/scratchpad/h$n.png"; f="$f[$n]"; n=$((n+1)); done
ffmpeg -v error -y $a -filter_complex "${f}vstack=$n" $o
