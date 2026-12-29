# hojaclip.sh salida clave… : 6 cuadros por clip de vid/nuevo
o=$1; shift; l=""; for k in "$@"; do ffmpeg -v error -y -i vid/nuevo/$k.mp4 -vf "fps=6/$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 vid/nuevo/$k.mp4),scale=640:360,tile=3x2" -frames:v 1 hojas/c_$k.png & l="$l hojas/c_$k.png"; done; wait; montage $l -tile 1x -geometry +0+6 $o; rm $l
