ls vid/crudo | xargs -P 4 -I{} sh -c '[ -s vid/par/{} ] || { python3 empareja_h.py vid/crudo/{} vid/par/_{} && mv vid/par/_{} vid/par/{}; }'
