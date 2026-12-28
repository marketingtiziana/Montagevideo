set -e
cd /home/user/a3
for k in "$@"; do
python3 gen12.py /home/user/a3 $k | tail -1
sed -i 's/async ({ project })/async ({ project, icon })/' edit_$k.jsx
python3 - $k <<'P'
import sys;k=sys.argv[1];f=f'/home/user/a3/edit_{k}.jsx';s=open(f).read()
if 'inter-900' not in s:
  i=s.index('\n',s.index('await project('))
  s=s[:i+1]+''.join(f'  await p.add("fonts/inter-{w}.woff2");\n' for w in (600,700,800,900))+s[i+1:]
open(f,'w').write(s)
P
cp edit_$k.jsx p_$k/
done
