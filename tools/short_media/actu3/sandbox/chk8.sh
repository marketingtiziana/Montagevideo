# Planche de contrôle (8 images) par short. Usage : bash chk8.sh <clé ...>
for k in "$@"; do cd ~/a3/p_$k; rm -f renders/f_*.png; FRAMES="1,5,9,13,17,21,25,29" timeout 200 higgsedit build edit_$k.jsx > build.log 2>&1; montage renders/f_*.png -tile 8x1 -geometry 270x480+4+4 -background '#222' ~/a3/c8_$k.jpg; echo "$k done $(ls renders/f_*.png|wc -l)"; done
