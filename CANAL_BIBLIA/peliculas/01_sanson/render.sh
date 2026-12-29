# espera los clips emparejados y arma los 53 trozos (4 a la vez); retoma si se corta
while pgrep -f "xargs -P 4 -I{} sh -c" >/dev/null; do sleep 5; done
ls vid/crudo | xargs -P 4 -I{} sh -c '[ -s vid/par/{} ] || { python3 empareja_h.py vid/crudo/{} vid/par/_{} && mv vid/par/_{} vid/par/{}; }'
python3 monta.py lista | xargs -P 4 -L1 sh -c '[ -s $(printf "sal/%s_%02d.mp4" $1 $0) ] || python3 monta.py trozo $0 $1'
ls sal | wc -l
