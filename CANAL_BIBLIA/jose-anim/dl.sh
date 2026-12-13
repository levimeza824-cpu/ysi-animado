# uso: bash dl.sh img|vid id url ...  (pares id url)
d=$1; shift
while [ $# -gt 1 ]; do curl -sS -o "$d/$1.${3:-}" "$2" & shift 2; done; wait
