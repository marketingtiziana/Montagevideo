# Planche de contrôle : une image à la fin de chaque plan. Usage : bash chk14.sh <clé ...>
for k in "$@"; do cd ~/a3/p_$k; rm -f renders/f_*.png
F=$(python3 -c "import json;print(','.join(['1']+[str(round(p['t1']-0.2,2)) for p in json.load(open('/home/user/a3/edit_$k'+'_plans.json')) if p['name']!='END'][1:]))")
FRAMES="$F" timeout 200 higgsedit build edit_$k.jsx > build.log 2>&1; montage $(ls -v renders/f_*.png) -tile 10x1 -geometry 270x480+3+3 -background '#222' -quality 82 ~/a3/c14_$k.jpg; echo "$k $F $(ls renders/f_*.png|wc -l)"; done
