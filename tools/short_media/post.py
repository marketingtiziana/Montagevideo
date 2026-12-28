import re
s=open('edit.jsx').read()
pat=re.compile(r'motion=\{\{enter:\{from:\{opacity:0,([^}]*)\},duration:([0-9.]+),easing:\{kind:"overshoot",amount:([0-9.]+)\}\}\}\}')
def rep(m):
    return f'motion={{{{enter:{{from:{{{m.group(1)}}},duration:{m.group(2)},easing:{{kind:"overshoot",amount:{m.group(3)}}}}}}}}} animate={{[{{property:"opacity",from:0,to:1,duration:0.15}}]}}'
s,n=pat.subn(rep,s); print('fixed',n)
open('proj/edit.jsx','w').write(s)
