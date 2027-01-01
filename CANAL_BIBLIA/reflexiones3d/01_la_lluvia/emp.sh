mkdir -p vid/e; ls vid/*.mp4 | xargs -P4 -I{} sh -c 'f=$(basename {} .mp4); [ -f vid/e/$f.mp4 ] || python3 ../../_motor/serie/empareja.py {} vid/e/$f.mp4 3'
