import sys;sys.path.insert(0,'/tmp/claude-0/s/098873126789/scratchpad/scripts')
from kit import *; from screens import *
w,h,d=SCREEN_SIZES['phone']
render([dict(html=chat_phone([('day',"Aujourd’hui"),('u',"Créer ma société à l’étranger, c’est simple ?"),('a',"Oui, c’est faisable ! Voici les grandes étapes : choisir le pays, la forme juridique, puis immatriculer la société.")],typing=True),out=S+'/c1/t_chat.png',w=w,h=h,dpr=d)])
device('iphone_hand',[((460,500),S+'/c1/t_chat.png')],S+'/c1/t_dev.png')
