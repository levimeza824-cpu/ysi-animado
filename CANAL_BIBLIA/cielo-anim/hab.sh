# hab.sh n...: clip hablado -> boca ajustada a la voz -> parejo
export OMP_NUM_THREADS=1 FPS=24
for k in "$@"; do rm -f vid/.$k.hecho; cp vid/${k}_orig.mp4 vid/$k.mp4; echo x > vid/.$k.job; python3 ../_motor/serie/labios.py . $k | tail -1; mv vid/$k.mp4 rev/.h$k.mp4; python3 ../_motor/serie/empareja.py rev/.h$k.mp4 vid/$k.mp4 2.5; done
